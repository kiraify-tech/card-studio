# Kiraify Card Studio

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · **한국어**

Kiraify Card Studio는 Kiraify Tech에서 공개한 오픈 소스 Agent Skill입니다. 설명, 디자인 소재 또는 참고 이미지로 양면 명함을 제작·재현·편집하고, 수정할 수 있는 `json_card_v1`과 앞뒷면 PNG를 내보낼 수 있습니다. **로컬에서 디자인하고 미리 보고 내보낼 때는 Kiraify 계정이 필요하지 않습니다.**

[Skill ZIP 다운로드](https://github.com/kiraify-tech/card-studio/releases/latest/download/kiraify-card-studio-skill.zip) · [소스 코드](kiraify-card-studio/) · [기여 안내(중국어)](CONTRIBUTING.md) · [토론 참여](https://github.com/kiraify-tech/card-studio/discussions)

![동봉된 예제로 렌더링한 편집 가능한 양면 명함](examples/preview.png)

로컬 렌더링에 사용할 [공식 글꼴 다운로드 링크](kiraify-card-studio/references/font-sources.md)도 제공합니다.

## 설치 및 사용

| 클라이언트 | 설치 방법 |
| --- | --- |
| WorkBuddy | **Skills → Add Skill → Upload Skill**에서 Skill ZIP을 선택합니다. [공식 문서](https://www.workbuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Skills-Market) |
| TRAE | ZIP의 압축을 푼 뒤 `SKILL.md`가 들어 있는 `kiraify-card-studio` 폴더를 프로젝트의 `.agents/skills/`에 넣습니다. 대화에서 `/`를 입력해 Skill을 선택합니다. [공식 문서](https://docs.trae.cn/ide_skills?lang=zh) |
| Codex | 압축을 푼 `kiraify-card-studio` 폴더를 프로젝트의 `.agents/skills/`에 넣고 대화에서 `$kiraify-card-studio`를 호출합니다. |
| ChatGPT | 계정과 워크스페이스에서 Skills 업로드를 지원하면 ZIP을 업로드합니다. [설치 안내(중국어)](kiraify-card-studio/references/chatgpt.md) |

[Skills CLI](https://www.skills.sh/docs)를 지원하는 에이전트에서는 GitHub에서 바로 설치할 수 있습니다.

```sh
npx skills add kiraify-tech/card-studio --skill kiraify-card-studio
```

> 짙은 네이비와 민트색의 양면 명함을 만들어 주세요. Kiraify에 연결하지 않고 편집 가능한 JSON과 앞뒷면 PNG를 내보내 주세요.

계정과 모델 사용량은 각 에이전트 플랫폼의 정책을 따릅니다. Kiraify에 저장하려면 [Kiraify MCP](https://mcp.kiraify.com/mcp)에 연결하고 로그인하세요. 새 명함을 만들거나 대표 명함의 디자인을 덮어쓸 수 있습니다. Kiraify 무료 플랜에서는 양면 디자인을 가져오고 기본 목록 레이아웃을 쓰며, 페이지 배경과 목록 바탕에 단색을 지정할 수 있습니다.

## 예제를 로컬에서 렌더링

Python 3.9 이상이 필요합니다. 저장소의 루트에서 다음 명령을 실행하면 동봉된 예제와 글꼴로 명함을 렌더링할 수 있습니다.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r kiraify-card-studio/scripts/requirements.txt
.venv/bin/python kiraify-card-studio/scripts/card_studio.py render \
  kiraify-card-studio/assets/examples/minimal.json \
  --profile kiraify-card-studio/assets/examples/profile.json \
  --out output
```

Windows에서는 가상 환경의 Python 명령에 `.venv\Scripts\python.exe`를 사용합니다. 앞면, 뒷면, 양면 미리보기, 레이아웃 보고서가 생성됩니다.

## 그림 아래에 글자 배치하기

[앞면 레이아웃 34종](kiraify-card-studio/references/compositions.md)과 디자인 스타일 14종을 자유롭게 조합할 수 있습니다. `--composition caption`을 지정하면 앞면의 모든 글자를 그림 아래에 배치하는 레이아웃 4종 중 하나를 자동으로 선택합니다.

```sh
.venv/bin/python kiraify-card-studio/scripts/card_studio.py compose \
  --profile kiraify-card-studio/assets/examples/sketchbook/skate_notes.json \
  --orientation portrait --style scrapbook --composition photo_caption \
  --image-share 70% --divider wave --framing breakout --out output/photo-wave
```

## 손그림 명함 만들기

![손그림 명함 예시 여섯 가지](examples/sketchbook.png)

양면 인쇄 레이아웃 14종과 ImageGen으로 만든 가상 인물 6명이 포함되어 있습니다. 위의 안내에 따라 의존성을 설치한 후 저장소 루트에서 다음 명령을 실행하세요.

```sh
.venv/bin/python kiraify-card-studio/scripts/card_studio.py print-example --style tide_journal --out output/tide
.venv/bin/python kiraify-card-studio/scripts/card_studio.py print-draft output/tide --out output/tide-plan.json
```

`output/tide/v2/proof.png`에서 레이어를 확인하세요. 두 번째 명령은 앞뒷면의 인물을 한 번에 교체할 수 있는 템플릿 초안을 저장합니다. 두 명령 모두 파일을 업로드하지 않습니다.

[예시 목록](kiraify-card-studio/references/print-release.md) · [인쇄 레이아웃](kiraify-card-studio/references/print-studio.md)

## 함께 만들기

- [Discussions](https://github.com/kiraify-tech/card-studio/discussions)에서 명함 스타일, 템플릿, 사용 경험을 이야기할 수 있습니다.
- [Issues](https://github.com/kiraify-tech/card-studio/issues/new/choose)에서 버그를 신고하거나 템플릿을 제안할 수 있습니다. 가능하면 재현 가능한 예시를 함께 올려 주세요.
- 템플릿, 디자인 규칙, 렌더러, 번역, 테스트를 개선하려면 Fork 후 Pull Request를 제출해 주세요. [JSON 형식](kiraify-card-studio/references/json-contract.md) · [디자인 문법](kiraify-card-studio/references/design-grammar.md)

Kiraify에서 작성한 코드, 문서와 템플릿에는 v2.4.1부터 [Apache License 2.0](LICENSE)이 적용됩니다. 이전에 [MIT 라이선스](https://github.com/kiraify-tech/card-studio/blob/b387cbd1b7907e74810072c4c0f2f3dbb2226040/LICENSE)로 배포한 자료에는 기존 라이선스가 계속 적용됩니다. 동봉된 글꼴, QR 코드 라이브러리와 감지 모델에는 [각 구성요소의 라이선스](THIRD_PARTY_NOTICES.md)가 적용됩니다.
