# Career Lens 개발 로그

## 2025-08-07

### 프로젝트 초기 설정
- 직군: ML/DL/AI Engineer로 변경
- POC Sprint 모드로 작업 시작
- 프론트엔드는 최소한으로 구현 후 나중에 개선 예정

### 기술 스택 결정
- Backend: Python + Flask (단일 app.py)
- Frontend: HTML + Chart.js (CDN)
- Data Storage: CSV 파일
- Scraping: requests + BeautifulSoup
- Keywords: 하드코딩된 ML/AI 키워드 사전

### ML/AI 키워드 사전 설계
```python
ML_KEYWORDS = {
    'frameworks': ['tensorflow', 'pytorch', 'keras', 'scikit-learn', 'xgboost'],
    'languages': ['python', 'r', 'sql', 'scala', 'java'],
    'cloud': ['aws', 'gcp', 'azure', 'sagemaker', 'vertex-ai'],
    'data': ['pandas', 'numpy', 'spark', 'hadoop', 'airflow'],
    'ml_ops': ['mlflow', 'kubeflow', 'docker', 'kubernetes'],
    'specialties': ['computer-vision', 'nlp', 'deep-learning', 'reinforcement-learning']
}
```

### 완료된 작업
- [x] app.py 기본 Flask 앱 구현
  - ML/AI 키워드 사전 하드코딩 (프레임워크, 언어, 클라우드, 데이터, MLOps, 전문분야)
  - 더미 데이터 3개 (토스, 당근, 네이버) 하드코딩
  - 키워드 추출 로직 구현 (정규식 기반)
  - CSV 저장/로드 기능
  - REST API 엔드포인트 (`/api/keyword-stats`)
- [x] requirements.txt 생성 (Flask, requests, beautifulsoup4)
- [x] 기본 디렉토리 구조 생성 (data/, templates/)
- [x] dashboard.html 기본 UI 구현
  - Chart.js를 이용한 막대그래프
  - 통계 박스 (총 공고수, 회사수, 최고 키워드)
  - 반응형 기본 스타일링

### 파일 구조
```
career_lens/
├── app.py              # Flask 앱 + 모든 로직
├── requirements.txt    # 의존성
├── WORK_LOG.md        # 작업 로그
├── README.md          # 프로젝트 설명
├── data/              # CSV 데이터 저장
└── templates/
    └── dashboard.html # 메인 대시보드
```

- [x] 가상환경 설정 (venv) 및 라이브러리 설치
- [x] test_api.py 테스트 스크립트 생성
- [x] 키워드 추출 로직 검증 완료
- [x] 더미 데이터 정상 작동 확인

### 테스트 결과
- ✅ 키워드 추출: "Python, TensorFlow, PyTorch, AWS, Docker, Kubernetes" → 정확히 추출됨
- ✅ 더미 데이터: 3개사 (토스, 당근, 네이버) 데이터 준비됨
- ✅ Flask 앱: http://127.0.0.1:5000 에서 정상 실행

### 실행 방법
```bash
# 가상환경 활성화 및 서버 실행
source venv/bin/activate
python app.py

# 브라우저에서 http://127.0.0.1:5000 접속
```

### Phase 1 MVP 완료 ✅
기본적인 POC가 작동합니다:
- ML/AI 키워드 사전 (40+ 키워드)
- 더미 데이터로 차트 시각화
- REST API 엔드포인트
- 반응형 웹 대시보드

### 다음 작업 (Phase 2)
- [ ] 실제 웹 스크래핑 로직 구현 (토스, 당근, 네이버)
- [ ] CSV 데이터 누적 기능
- [ ] 더 정교한 키워드 매칭 로직