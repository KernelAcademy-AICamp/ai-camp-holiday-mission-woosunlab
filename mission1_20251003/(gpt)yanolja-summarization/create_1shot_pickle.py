import json
import os

# --- 1. 우리가 사용할 JSON 파일 경로를 지정합니다 ---
json_path = './res/grand_chosun_Pusan.json'

# --- 2. JSON 파일을 읽어서 리뷰 리스트를 불러옵니다 ---
try:
    with open(json_path, 'r', encoding='utf-8') as f:
        review_list = json.load(f)
    print(f"✅ '{json_path}' 파일을 성공적으로 불러왔습니다. 총 {len(review_list)}개의 리뷰가 있습니다.")
except FileNotFoundError:
    print(f"❌ 오류: '{json_path}' 파일을 찾을 수 없습니다. 파일 이름과 경로를 다시 확인해주세요.")
    exit() # 파일이 없으면 프로그램 종료

# --- 3. 모든 리뷰를 하나의 텍스트 덩어리로 합칩니다 ---
# model.ipynb에서 사용했던 형식과 똑같이 만들어 줍니다.
reviews_text_list = []
for r in review_list:
    # 리뷰 텍스트가 너무 짧지 않은 경우에만 추가 (선택 사항)
    if len(r['review']) > 20:
        reviews_text_list.append('[REVIEW_START]' + r['review'] + '[REVIEW_END]')

# 리스트에 담긴 모든 리뷰를 줄바꿈(\n)으로 연결하여 하나의 긴 텍스트로 만듭니다.
reviews_for_1shot_example = '\n'.join(reviews_text_list)

print("\n--- [리뷰 데이터 준비 완료] ---")
# 합쳐진 리뷰 텍스트의 일부를 출력해서 잘 만들어졌는지 확인합니다.
print(reviews_for_1shot_example[:500])
print("---------------------------\n")

# --- 4. '모범적인' 요약문을 직접 작성하여 변수에 저장합니다 ---
# 아래 내용은 제가 임의로 작성한 예시입니다.
# 직접 grand_chosun_Pusan.json 리뷰를 읽고, 더 좋은 요약문으로 수정해보세요!
golden_summary = """그랜드 조선 부산은 해운대 해변 바로 앞에 위치하여 전망과 접근성이 매우 뛰어나다는 평가가 많습니다. 특히 수영장과 같은 부대시설에 대한 만족도가 높으며, 직원들의 친절한 서비스가 장점으로 꾸준히 언급됩니다. 다만, 일부 리뷰에서는 주말 체크인 시 대기 시간이 길다는 점과 다소 높은 가격대가 아쉬운 점으로 지적되기도 했습니다. 전반적으로 가족 단위의 호캉스 여행객들에게 좋은 선택지가 될 수 있는 숙소입니다."""

print("--- [모범 요약문 준비 완료] ---")
print(golden_summary)
print("---------------------------\n")

import pickle # pickle 라이브러리를 임포트합니다.

# --- 5. 리뷰와 요약문을 딕셔너리로 묶습니다 ---
# 나중에 'reviews', 'summary' 라는 키로 쉽게 데이터를 꺼내 쓸 수 있습니다.
one_shot_data = {
    'reviews': reviews_for_1shot_example,
    'summary': golden_summary
}

# --- 6. 딕셔너리를 pickle 파일로 저장합니다 ---
output_dir = './res'
pickle_path = os.path.join(output_dir, '1shot.pickle')

# 'wb'는 'write binary'의 약자로, pickle 저장 시 반드시 사용해야 합니다.
with open(pickle_path, 'wb') as f:
    pickle.dump(one_shot_data, f)

print(f"✅✅✅ '{pickle_path}' 파일이 성공적으로 생성되었습니다! ✅✅✅")

