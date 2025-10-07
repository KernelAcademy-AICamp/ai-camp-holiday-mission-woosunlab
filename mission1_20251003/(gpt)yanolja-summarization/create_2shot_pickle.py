import json
import os
import pickle

def preprocess_reviews_from_file(json_path):
    """지정된 json 파일에서 리뷰를 읽어 하나의 텍스트로 합치는 함수"""
    try:
        with open(json_path, 'r', encoding='utf-8') as f:
            review_list = json.load(f)
        print(f"✅ '{json_path}' 로드 완료. (리뷰 {len(review_list)}개)")
    except FileNotFoundError:
        print(f"❌ 오류: '{json_path}' 파일을 찾을 수 없습니다.")
        return None
    
    reviews_text_list = []
    for r in review_list:
        if len(r.get('review', '')) > 20: # .get()으로 'review' 키가 없는 경우에도 대비
            reviews_text_list.append('[REVIEW_START]' + r['review'] + '[REVIEW_END]')
            
    return '\n'.join(reviews_text_list)

# --- 예제 1: 그랜드조선 부산 데이터 ---
print("--- [예제 1: 부산] 데이터 처리 시작 ---")
reviews_busan = preprocess_reviews_from_file('./res/grand_chosun_Pusan.json')

# ✨ 중요 ✨: 부산 리뷰를 직접 읽고, '모범적인' 요약문을 여기에 작성합니다.
golden_summary_busan = """그랜드 조선 부산은 해운대 해변 바로 앞에 위치하여 전망과 접근성이 매우 뛰어나다는 평가가 많습니다. 특히 수영장과 같은 부대시설에 대한 만족도가 높으며, 직원들의 친절한 서비스가 장점으로 꾸준히 언급됩니다. 다만, 일부 리뷰에서는 주말 체크인 시 대기 시간이 길다는 점과 다소 높은 가격대가 아쉬운 점으로 지적되기도 했습니다. 전반적으로 가족 단위의 호캉스 여행객들에게 좋은 선택지가 될 수 있는 숙소입니다."""
print("... 부산 모범 요약문 준비 완료\n")

# --- 예제 2: 그랜드조선 서울 데이터 ---
print("--- [예제 2: 서울] 데이터 처리 시작 ---")
reviews_seoul = preprocess_reviews_from_file('./res/grand_chosun_Seoul.json') # 파일 경로만 변경

# ✨ 중요 ✨: 서울 리뷰를 직접 읽고, '모범적인' 요약문을 여기에 작성합니다.
golden_summary_seoul = """그랜드 조선 서울은 강남 중심부에 위치하여 비즈니스와 쇼핑을 위한 최적의 접근성을 자랑합니다. 객실은 현대적이고 고급스러운 인테리어로 좋은 평가를 받으며, 특히 조선델리 등 식음업장에 대한 만족도가 높습니다. 다만, 도심에 위치한 특성상 부산점에 비해 수영장 규모가 아쉽다는 의견과 주차 공간이 협소하다는 일부 불만이 제기되었습니다. 품격 있는 도심 호캉스를 원하는 고객에게 추천됩니다."""
print("... 서울 모범 요약문 준비 완료\n")
# --- 최종 단계: 두 예제를 리스트로 묶어 pickle 파일로 저장 ---

# 각 예제를 딕셔너리로 만들고, 이들을 하나의 리스트에 담습니다.
two_shot_data = [
    {
        'reviews': reviews_busan,
        'summary': golden_summary_busan
    },
    {
        'reviews': reviews_seoul,
        'summary': golden_summary_seoul
    }
]

# 파일 저장 경로 설정 및 저장
output_dir = './res'
pickle_path = os.path.join(output_dir, '2shot.pickle') # 파일 이름: 2shot.pickle

with open(pickle_path, 'wb') as f:
    pickle.dump(two_shot_data, f)

print(f"✅✅✅ '{pickle_path}' 파일이 성공적으로 생성되었습니다! ✅✅✅")
print(f"총 {len(two_shot_data)}개의 예제가 저장되었습니다.")