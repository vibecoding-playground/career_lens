#!/usr/bin/env python3
"""간단한 API 테스트 스크립트"""

import sys
import os

# Flask 앱 import를 위해 경로 추가
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app import extract_keywords_from_text, DUMMY_JOBS, ML_KEYWORDS

def test_keyword_extraction():
    """키워드 추출 기능 테스트"""
    print("=== 키워드 추출 테스트 ===")
    
    test_text = "Python, TensorFlow, PyTorch를 활용한 머신러닝 모델 개발. AWS, Docker, Kubernetes 경험 필수."
    
    keywords = extract_keywords_from_text(test_text)
    print(f"테스트 텍스트: {test_text}")
    print(f"추출된 키워드: {dict(keywords)}")
    print()

def test_dummy_data():
    """더미 데이터 확인"""
    print("=== 더미 데이터 확인 ===")
    for i, job in enumerate(DUMMY_JOBS, 1):
        print(f"{i}. {job['company']} - {job['title']}")
        print(f"   키워드: {job['keywords_found']}")
    print()

def test_ml_keywords():
    """ML 키워드 사전 확인"""
    print("=== ML 키워드 사전 ===")
    for category, keywords in ML_KEYWORDS.items():
        print(f"{category}: {keywords[:5]}..." if len(keywords) > 5 else f"{category}: {keywords}")
    print()

if __name__ == "__main__":
    test_keyword_extraction()
    test_dummy_data()
    test_ml_keywords()
    print("✅ 모든 테스트 완료!")