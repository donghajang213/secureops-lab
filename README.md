# SecureOps Lab

보안 점검·조치 이력 관리 서비스를 직접 개발하고,
Kubernetes에서 배포·운영·보안을 실습하는 개인 프로젝트입니다.

## 목표

- 웹 서비스 개발 및 컨테이너화
- Kubernetes 배포·장애 복구·보안 설정
- CI/CD에 테스트와 보안 검사 통합
- 로그·모니터링을 통한 문제 분석
- 로컬 구축 후 AWS 배포 실습

## 진행 순서

1. GitHub 기반 코드·작업 이력 관리
2. FastAPI·PostgreSQL 기반 서비스 개발
3. Docker 및 Kubernetes 배포
4. GitHub Actions 보안 검사 자동화
5. 모니터링·보안 검증
6. AWS 이전 및 GitLab CI/CD·Jenkins 비교

## 현재 상태

- WSL2 Ubuntu·Git·Docker 환경 확인 완료
- 프로젝트 저장소 초기화 완료

## 백엔드 로컬 실행

WSL2 Ubuntu에서 프로젝트 최상위 폴더를 기준으로 실행합니다.

```bash
python3 -m venv backend/.venv
source backend/.venv/bin/activate
python -m pip install -r backend/requirements.txt
fastapi dev backend/main.py
```

- 상태 확인: http://127.0.0.1:8000/health
- API 문서: http://127.0.0.1:8000/docs
- 서버 종료: Ctrl+C

현재 `/health`는 애플리케이션의 HTTP 응답만 확인하며,
데이터베이스 등 외부 의존성의 정상 여부는 확인하지 않습니다.
