import datetime
import os
import json
import pickle
from dateutil import parser
from openai import OpenAI
import gradio as gr

# .env 파일에서 API 키를 로드합니다.
from dotenv import load_dotenv
load_dotenv()
OPENAI_API_KEY = os.environ.get("OPENAI_API_KEY")

Mapping = {
    '을왕리': './res/reviews.json',
    '부산': './res/grand_chosun_Pusan.json',
    '서울': './res/grand_chosun_Seoul.json'
}

# 2-shot 피클을 사용합니다.
with open('./res/prompt_2shot.pickle', 'rb') as f:
    two_shot_examples = pickle.load(f)

examples_text = ""
for i, example in enumerate(two_shot_examples):
    examples_text += f"[모범 예시 {i+1} 리뷰]\n{example['reviews']}\n\n"
    examples_text += f"[모범 예시 {i+1} 요약]\n{example['summary']}\n\n---\n\n"

# 💡 1. 프롬프트 '틀' 수정: 요약 종류를 명시할 자리를 만듭니다.
PROMPT_TEMPLATE = f"""당신은 주어진 숙소 리뷰들을 분석하여 요약하는 전문가입니다.
다음은 여러 개의 리뷰들과 그에 대한 모범적인 '종합 요약' 예시입니다. 이 예시들의 스타일과 내용을 참고하여 요청을 수행해주세요.

{examples_text}
[실제 요약할 리뷰]
{{reviews_to_summarize}}

[요청 사항]
주어진 [실제 요약할 리뷰] 내용만을 바탕으로, 이 숙소의 {{summary_type}}에 대해서만 3~4문장으로 요약해주세요.

[요약 결과]
"""

def preprocess_reviews(path):
    with open(path, 'r', encoding='utf-8') as f:
        review_list = json.load(f)

    reviews_good, reviews_bad = [], []
    current_date = datetime.datetime.now()
    date_boundary = current_date - datetime.timedelta(days=6*30)

    for r in review_list:
        review_date_str = r.get('date', None)
        try:
            review_date = parser.parse(review_date_str) if review_date_str else current_date
        except (ValueError, TypeError):
            review_date = current_date

        if review_date < date_boundary:
            continue

        review_text = r.get('review', '')
        if len(review_text) < 20:
            continue
            
        if r.get('stars', 0) == 5:
            reviews_good.append('[REVIEW_START]' + review_text + '[REVIEW_END]')
        else:
            reviews_bad.append('[REVIEW_START]' + review_text + '[REVIEW_END]')

    reviews_good_text = '\n'.join(reviews_good)
    reviews_bad_text = '\n'.join(reviews_bad)
    return reviews_good_text, reviews_bad_text

# 💡 2. summarize 함수 수정: 'summary_type' 인자를 받도록 변경
def summarize(reviews, summary_type):
    # '틀'에 실제 리뷰 내용과 '요약 종류'를 모두 채워넣습니다.
    final_prompt = PROMPT_TEMPLATE.format(
        reviews_to_summarize=reviews, 
        summary_type=summary_type
    )
    
    client = OpenAI(api_key=OPENAI_API_KEY)
    try:
        completion = client.chat.completions.create(
            model='gpt-4o-mini',
            messages=[{'role': 'user', 'content': final_prompt}],
            temperature=0.0
        )
        return completion.choices[0].message.content
    except Exception as e:
        print(f"OpenAI API 호출 중 오류 발생: {e}")
        return "요약 생성에 실패했습니다."

# 💡 3. fn 함수 수정: summarize 호출 시 요약 종류를 명시
def fn(accom_name):
    path = Mapping[accom_name]
    reviews_good, reviews_bad = preprocess_reviews(path)

    # 긍정 요약 요청 시 "긍정적인 특징과 장점"이라고 명시
    summary_good = summarize(reviews_good, summary_type="긍정적인 특징과 장점")
    # 부정 요약 요청 시 "부정적인 특징과 단점"이라고 명시
    summary_bad = summarize(reviews_bad, summary_type="부정적인 특징과 단점")

    return summary_good, summary_bad

def run_demo():
    demo = gr.Interface(
        fn=fn,
        inputs=[gr.Radio(['을왕리', '부산', '서울'], label='숙소')],
        outputs=[gr.Textbox(label='높은 평점 요약'), gr.Textbox(label='낮은 평점 요약')]
    )
    demo.launch() 

if __name__ == '__main__':
    run_demo()