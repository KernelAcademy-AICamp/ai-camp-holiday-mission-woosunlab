import json
import os
import sys
import time
from bs4 import BeautifulSoup
from selenium import webdriver

# 크롤링할 대상 URL 모델 고도화를 위해 생략


def crawl_yanolja_reviews(name, url):
    """
    지정된 야놀자 URL에서 리뷰를 크롤링하여 JSON 파일로 저장합니다.
    """
    review_list = []
    
    # Selenium WebDriver 설정
    options = webdriver.ChromeOptions()
    # options.add_argument('--headless')  # 필요하다면 이 줄의 주석을 풀어 브라우저 창 없이 실행
    options.add_argument('--log-level=3') # 콘솔 로그 최소화
    driver = webdriver.Chrome(options=options)
    
    # --- try...finally 구문 시작 ---
    try:
        driver.get(url)
        print("페이지 로딩을 위해 3초 대기합니다...")
        time.sleep(3)

        # 페이지 끝까지 스크롤하여 모든 리뷰를 로드
        scroll_count = 10
        print("페이지 스크롤을 시작합니다...")
        for i in range(scroll_count):
            driver.execute_script('window.scrollTo(0, document.body.scrollHeight);')
            time.sleep(2)
            print(f"({i+1}/{scroll_count}) 스크롤 진행 중...")
        
        print("스크롤 완료. 페이지 정보 파싱을 시작합니다.")
        html = driver.page_source
        soup = BeautifulSoup(html, 'html.parser')

        # 각 리뷰를 감싸고 있는 전체 컨테이너 요소를 선택
        review_containers = soup.select("div.review-item-container")
        print(f"총 {len(review_containers)}개의 리뷰를 찾았습니다.")

        if not review_containers:
            print("경고: 리뷰를 찾을 수 없습니다. 웹사이트의 CSS 클래스명이 변경되었을 수 있습니다.")
            return

        # for...in 구문을 사용하여 각 리뷰 컨테이너를 순회
        for container in review_containers:
            try:
                review_text_element = container.select_one('p.content-text')
                review_text = review_text_element.text.strip() if review_text_element else "리뷰 텍스트 없음"

                date_element = container.select_one('p.css-6lreu3')
                date = date_element.text.strip() if date_element else "날짜 정보 없음"

                filled_stars = container.select('path[d^="M12.638"]')
                star_cnt = len(filled_stars)

                review_dict = {
                    'review': review_text,
                    'stars': star_cnt,
                    'date': date
                }
                review_list.append(review_dict)

            except Exception as e:
                print(f"일부 리뷰를 파싱하는 데 실패했습니다: {e}. 해당 리뷰는 건너뜁니다.")
                continue
    
    # --- try에 대한 finally 블록 ---
    finally:
        # 에러 발생 여부와 관계없이 항상 드라이버를 안전하게 종료
        print("크롬 드라이버를 종료합니다.")
        driver.quit()

    # --- 파일 저장 부분 (try...finally 구문 바깥) ---
    if not review_list:
        print("저장할 리뷰 데이터가 없습니다. 파일 생성을 건너뜁니다.")
        return

    output_dir = './res'
    os.makedirs(output_dir, exist_ok=True)
    
    file_path = os.path.join(output_dir, f'{name}.json')
    print(f"'{file_path}' 경로에 파일 저장을 시작합니다...")
    
    with open(file_path, 'w', encoding='utf-8') as f:
        json.dump(review_list, f, indent=4, ensure_ascii=False)
        
    print(f"총 {len(review_list)}개의 리뷰를 성공적으로 저장했습니다!")


if __name__ == '__main__':
    name, url =sys.argv[1], sys.argv[2] # 모델고도화를 위해서 적용
    print(f"--- 파릴명: '{name}.json', url: {url} ---")
    crawl_yanolja_reviews(name=name, url=url)
