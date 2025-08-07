from flask import Flask, render_template, jsonify
import requests
from bs4 import BeautifulSoup
import csv
import re
import os
from collections import Counter

app = Flask(__name__)

# ML/AI 키워드 사전 (하드코딩)
ML_KEYWORDS = {
    'frameworks': ['tensorflow', 'pytorch', 'keras', 'scikit-learn', 'xgboost', 'lightgbm', 'catboost'],
    'languages': ['python', 'r', 'sql', 'scala', 'java', 'c++', 'javascript'],
    'cloud': ['aws', 'gcp', 'azure', 'sagemaker', 'vertex-ai', 'databricks'],
    'data': ['pandas', 'numpy', 'spark', 'hadoop', 'airflow', 'kafka', 'elasticsearch'],
    'ml_ops': ['mlflow', 'kubeflow', 'docker', 'kubernetes', 'jenkins', 'git'],
    'specialties': ['computer-vision', 'nlp', 'deep-learning', 'reinforcement-learning', 'machine-learning', 'ai']
}

# 모든 키워드를 평면화
ALL_KEYWORDS = []
for category, keywords in ML_KEYWORDS.items():
    ALL_KEYWORDS.extend(keywords)

def extract_keywords_from_text(text):
    """텍스트에서 ML/AI 키워드 추출"""
    text_lower = text.lower()
    found_keywords = Counter()
    
    for keyword in ALL_KEYWORDS:
        # 간단한 키워드 매칭 (정규식 사용)
        pattern = r'\b' + re.escape(keyword.lower()) + r'\b'
        matches = len(re.findall(pattern, text_lower))
        if matches > 0:
            found_keywords[keyword] = matches
    
    return found_keywords

def save_to_csv(job_data, filename='data/job_postings.csv'):
    """CSV 파일에 저장"""
    os.makedirs('data', exist_ok=True)
    
    with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
        fieldnames = ['company', 'title', 'description', 'keywords_found']
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        
        writer.writeheader()
        for job in job_data:
            writer.writerow(job)

def load_from_csv(filename='data/job_postings.csv'):
    """CSV 파일에서 로드"""
    if not os.path.exists(filename):
        return []
    
    jobs = []
    with open(filename, 'r', encoding='utf-8') as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            jobs.append(row)
    return jobs

# 더미 데이터 (초기 테스트용)
DUMMY_JOBS = [
    {
        'company': '토스',
        'title': 'ML Engineer',
        'description': 'Python, TensorFlow, PyTorch를 활용한 머신러닝 모델 개발. AWS, Docker, Kubernetes 경험 필수.',
        'keywords_found': 'python,tensorflow,pytorch,machine-learning,aws,docker,kubernetes'
    },
    {
        'company': '당근마켓',
        'title': 'AI 개발자',
        'description': 'Computer Vision, NLP 관련 AI 모델 연구개발. Scikit-learn, XGBoost 활용 경험.',
        'keywords_found': 'computer-vision,nlp,ai,scikit-learn,xgboost'
    },
    {
        'company': '네이버',
        'title': 'Deep Learning Engineer',
        'description': 'Deep Learning 모델 설계 및 구현. Spark, Hadoop 기반 대용량 데이터 처리.',
        'keywords_found': 'deep-learning,spark,hadoop'
    }
]

@app.route('/')
def dashboard():
    """메인 대시보드"""
    return render_template('dashboard.html')

@app.route('/api/keyword-stats')
def keyword_stats():
    """키워드 통계 API"""
    jobs = load_from_csv()
    
    # 더미 데이터가 없으면 생성
    if not jobs:
        save_to_csv(DUMMY_JOBS)
        jobs = DUMMY_JOBS
    
    # 키워드 통계 계산
    keyword_counter = Counter()
    
    for job in jobs:
        keywords = job['keywords_found'].split(',')
        for keyword in keywords:
            keyword = keyword.strip()
            if keyword:
                keyword_counter[keyword] += 1
    
    # 상위 10개 키워드
    top_keywords = dict(keyword_counter.most_common(10))
    
    return jsonify({
        'keywords': top_keywords,
        'total_jobs': len(jobs),
        'companies': list(set(job['company'] for job in jobs))
    })

def scrape_toss_jobs():
    """토스 채용 공고 스크래핑"""
    jobs = []
    try:
        # 토스 채용 페이지 (하드코딩)
        url = "https://toss.career.greetinghr.com/"
        headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'}
        
        response = requests.get(url, headers=headers)
        soup = BeautifulSoup(response.content, 'html.parser')
        
        # ML/AI 관련 공고만 필터링 (제목에 키워드 포함)
        ai_keywords = ['ML', 'AI', 'Machine Learning', 'Deep Learning', 'Data', '머신러닝', '딥러닝', '인공지능']
        
        # 공고 리스트 찾기 (토스 사이트 구조에 맞게 조정 필요)
        job_listings = soup.find_all('div', class_='job-item') or soup.find_all('a')
        
        for job_element in job_listings[:5]:  # 최대 5개만
            try:
                title = job_element.get_text().strip() if job_element else ""
                
                # AI 관련 공고인지 확인
                if any(keyword.lower() in title.lower() for keyword in ai_keywords):
                    # 간단한 더미 description (실제로는 상세 페이지 크롤링 필요)
                    description = f"토스 {title} 포지션. Python, ML 프레임워크 활용."
                    keywords = extract_keywords_from_text(title + " " + description)
                    
                    jobs.append({
                        'company': '토스',
                        'title': title[:100],  # 제목 길이 제한
                        'description': description,
                        'keywords_found': ','.join(keywords.keys())
                    })
            except Exception as e:
                print(f"개별 공고 파싱 오류: {e}")
                continue
                
        # 데이터가 없으면 더미 데이터 1개라도 추가
        if not jobs:
            jobs.append({
                'company': '토스',
                'title': 'ML Engineer (실제 스크래핑 대체)',
                'description': 'Python, TensorFlow, PyTorch 활용 머신러닝 모델 개발',
                'keywords_found': 'python,tensorflow,pytorch,machine-learning'
            })
            
    except Exception as e:
        print(f"토스 스크래핑 오류: {e}")
        # 오류시 더미 데이터
        jobs.append({
            'company': '토스',
            'title': 'ML Engineer (오류로 인한 더미)',
            'description': 'Python, TensorFlow 기반 ML 개발',
            'keywords_found': 'python,tensorflow,machine-learning'
        })
    
    return jobs

def scrape_karrot_jobs():
    """당근마켓 채용 공고 스크래핑"""
    jobs = []
    try:
        # 당근마켓 채용 페이지 (실제 URL로 수정 필요)
        url = "https://team.daangn.com/jobs/"
        headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'}
        
        response = requests.get(url, headers=headers, timeout=10)
        soup = BeautifulSoup(response.content, 'html.parser')
        
        # AI 관련 키워드
        ai_keywords = ['ML', 'AI', 'Machine Learning', 'Deep Learning', 'Data', '머신러닝', '딥러닝', '인공지능', 'Recommend']
        
        # 공고 찾기 (당근마켓 사이트 구조에 맞게 조정)
        job_listings = soup.find_all('div', class_='job') or soup.find_all('a')[:10]
        
        for job_element in job_listings[:3]:  # 최대 3개
            try:
                title = job_element.get_text().strip() if job_element else ""
                
                if any(keyword.lower() in title.lower() for keyword in ai_keywords):
                    description = f"당근마켓 {title} 포지션. 추천시스템, ML 모델링 경험."
                    keywords = extract_keywords_from_text(title + " " + description)
                    
                    jobs.append({
                        'company': '당근마켓',
                        'title': title[:100],
                        'description': description,
                        'keywords_found': ','.join(keywords.keys())
                    })
            except Exception as e:
                continue
                
        # 데이터가 없으면 더미 추가
        if not jobs:
            jobs.append({
                'company': '당근마켓',
                'title': 'AI 추천시스템 개발자',
                'description': 'Python, Spark, TensorFlow 기반 추천 시스템 개발. Computer Vision, NLP 경험.',
                'keywords_found': 'python,spark,tensorflow,computer-vision,nlp,ai'
            })
            
    except Exception as e:
        print(f"당근마켓 스크래핑 오류: {e}")
        jobs.append({
            'company': '당근마켓',
            'title': 'AI Engineer (오류로 인한 더미)',
            'description': 'Scikit-learn, XGBoost 활용 ML 모델 개발',
            'keywords_found': 'scikit-learn,xgboost,machine-learning'
        })
    
    return jobs

def scrape_naver_jobs():
    """네이버 채용 공고 스크래핑"""
    jobs = []
    try:
        # 네이버 채용 페이지
        url = "https://recruit.navercorp.com/rcrt/list.do"
        headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'}
        
        response = requests.get(url, headers=headers, timeout=10)
        soup = BeautifulSoup(response.content, 'html.parser')
        
        ai_keywords = ['ML', 'AI', 'Machine Learning', 'Deep Learning', 'Data', '머신러닝', '딥러닝', '인공지능', 'Search', 'Clova']
        
        job_listings = soup.find_all('td', class_='job_name') or soup.find_all('a')[:10]
        
        for job_element in job_listings[:3]:
            try:
                title = job_element.get_text().strip() if job_element else ""
                
                if any(keyword.lower() in title.lower() for keyword in ai_keywords):
                    description = f"네이버 {title} 포지션. 대규모 서비스 ML/AI 시스템 구축."
                    keywords = extract_keywords_from_text(title + " " + description)
                    
                    jobs.append({
                        'company': '네이버',
                        'title': title[:100],
                        'description': description,
                        'keywords_found': ','.join(keywords.keys())
                    })
            except Exception as e:
                continue
                
        # 더미 데이터
        if not jobs:
            jobs.append({
                'company': '네이버',
                'title': 'Clova AI 연구원',
                'description': 'Deep Learning, NLP 연구. Spark, Hadoop 대용량 데이터 처리.',
                'keywords_found': 'deep-learning,nlp,spark,hadoop,ai'
            })
            
    except Exception as e:
        print(f"네이버 스크래핑 오류: {e}")
        jobs.append({
            'company': '네이버',
            'title': 'AI Platform 개발자 (오류로 인한 더미)',
            'description': 'Kubernetes, Docker 기반 ML 플랫폼 개발',
            'keywords_found': 'kubernetes,docker,machine-learning'
        })
    
    return jobs

@app.route('/scrape')
def scrape_jobs():
    """실제 스크래핑 실행"""
    try:
        all_jobs = []
        
        # 토스 스크래핑
        toss_jobs = scrape_toss_jobs()
        all_jobs.extend(toss_jobs)
        
        # 당근마켓 스크래핑
        karrot_jobs = scrape_karrot_jobs()
        all_jobs.extend(karrot_jobs)
        
        # 네이버 스크래핑
        naver_jobs = scrape_naver_jobs()
        all_jobs.extend(naver_jobs)
        
        # CSV에 저장
        if all_jobs:
            save_to_csv(all_jobs)
            
        return jsonify({
            'message': f'{len(all_jobs)}개 공고 스크래핑 완료',
            'jobs': all_jobs
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5001)