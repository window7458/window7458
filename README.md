### 박주영 | 인하대학교 인공지능공학과

컴퓨터 비전 모델을 실제 서비스까지 연결하는 작업을 주로 함.

[LinkedIn](https://www.linkedin.com/in/juyoung-park-b15335453/) · [Hugging Face](https://huggingface.co/window7458) · [SayEye 데모](https://huggingface.co/spaces/window7458/sayeye-hitbox-demo)

#### Projects
| 프로젝트 | 내용 | 기술 |
|---|---|---|
| [SayEye](https://github.com/window7458/sayeye) | 시각장애인 보행 보조 AI. 스마트폰 영상에서 다가오는 위험을 먼저 음성으로 알림 (캡스톤, 2026). **VLM 연결 외 전반 담당**: YOLO11n-seg 10클래스 데이터 구축·학습(mAP50 0.361→0.473), 지면 히트박스 위험 판단 트리거(경고 Recall 0.833), 자이로·가속도 센서 융합, FastAPI·WebSocket 서버와 보행자·보호자 PWA, 음성 명령·TTS, 길 안내·버스·지하철 연동, Cloud Run GPU 배포 | YOLO11, FastAPI, WebSocket, Cloud Run GPU |
| [realcolon-sam2-polyp](https://github.com/window7458/realcolon-sam2-polyp) | 대장내시경 전체 시술 영상의 용종 추적·개수 세기. 재등장 재프롬프트와 SAMURAI로 성공률 4.3배 (2026) | SAM2, SAMURAI, YOLO11 |
| [inha-worldmodel](https://github.com/window7458/inha-worldmodel) | 행동 조건 로봇 영상 생성 (INHA AI Challenge, 2026) | Cosmos-Predict2.5, LoRA |
| [smishing-guard-api](https://github.com/window7458/smishing-guard-api) | 스미싱 문자 분석 서비스 백엔드와 프론트 연동 (2026) | FastAPI, React, Docker |
| [gongbuhaera](https://github.com/window7458/gongbuhaera) | 영어 과외 학생용 학습 PWA. 스트릭·리그 게임화, 발음 평가, 푸시 알림 (2026) | Firebase, JavaScript, Azure Speech |
| [dacon-ai-text-detection](https://github.com/window7458/dacon-ai-text-detection) | AI 생성 텍스트 문단 단위 판별, F1 0.925 (데이콘, 2025) | KoBERT, KoRoBERTa, XGBoost, LightGBM |
| [Petorial](https://github.com/window7458/Petorial) | 반려견 입양 전 미리 키워 보기와 입양 후 생활 가이드 앱 (팀 프로젝트, 기획 중, 2026) | 기획 단계 |
| [inha-lms-assistant](https://github.com/window7458/inha-lms-assistant) | LMS 과제·웹강 마감을 모아 캘린더로 보내는 도우미 (2024) | Streamlit, Selenium, Google Calendar API |
| [inha-studyroom-hackathon](https://github.com/window7458/inha-studyroom-hackathon) | 스터디룸 이용 현황과 PIN 출입 확인 (교내 해커톤, 2024) | Flask, Socket.IO, React |

#### Stack
Computer Vision (Object Detection, Instance Segmentation, Object Tracking), Python, PyTorch, Ultralytics YOLO, Hugging Face, FastAPI, Flask, React, Docker, Google Cloud Run
