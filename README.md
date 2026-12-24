# 지방이전 입법동향 · 시범판

공개자료 전용입니다. 저장소와 사이트, 키워드 및 누적 기록이 공개될 수 있습니다. 내부 검토자료나 조직명, 연락처, 인증키를 파일에 넣지 마세요.

## 최초 배포

1. 팀이 관리할 GitHub 조직에 빈 저장소를 만듭니다. 공개가 승인된 경우에만 Public을 선택합니다. README 자동 추가는 끕니다.
2. Windows에서 ZIP 압축을 풀고 README.md가 있는 폴더에서 PowerShell을 엽니다. Git 설치와 저장소 쓰기 권한이 필요합니다. 아래 OWNER와 REPO를 실제 값으로 교체합니다. 숨김 폴더 .github도 포함돼야 합니다.

```powershell
git init -b main
git add .
git commit -m "Set up legislative watch"
git remote add origin https://github.com/OWNER/REPO.git
git push -u origin main
```

3. 저장소 Settings → Pages → Build and deployment → Source에서 GitHub Actions를 선택합니다. 첫 push 시 설정 전이라 실패할 수 있습니다.
4. [열린국회정보](https://open.assembly.go.kr/)의 의안 접수목록(BILLRCP) 인증키를 Settings → Secrets and variables → Actions → New repository secret에 ASSEMBLY_KEY로 등록합니다. 없어도 국민참여입법센터만 조회합니다. 키는 채팅이나 코드에 쓰지 마세요.
5. Actions → Legislative watch → Run workflow → main 실행 후 publish 단계와 Pages 주소를 확인합니다. 기본 주소는 https://OWNER.github.io/REPO/ 입니다. 다른 브라우저에서 확인한 뒤 팀에 링크를 공유합니다.

## 인수인계 및 확인

- 관리자 2명에게 권한을 주고 후임자가 직접 수동 실행 및 API 키 교체를 테스트합니다. 발령 전 예약 실행이 실제로 갱신되는지도 확인합니다.
- 매시 13분과 43분에 예약됩니다. 지연·누락 가능성이 있습니다. 공개 저장소에서 60일간 활동이 없으면 예약이 중지될 수 있으므로 매월 Actions에서 확인합니다. 화면 새로고침은 최근 배포본만 다시 표시합니다.
- 키워드는 keywords.txt에 한 줄에 하나씩 적습니다. 제목 공백을 제거한 뒤 부분 일치로 찾습니다. 변경 전 이력은 유지합니다. 일치 자료는 식별자별 최근 최초 포착 순 최대 2천 건을 history.json에 보관합니다. main에 자동 커밋 권한이 필요합니다. 보호 규칙과 충돌하면 관리자가 별도 저장 방식을 검토하세요.
- 국민참여입법센터 각 목록 앞 3쪽까지 순서대로 시도합니다. 링크가 인식되지 않으면 첫 화면 일부만 수집합니다. API는 제22대 접수목록 첫 페이지 최대 500건을 요청합니다. 정렬과 완전성을 보장하지 않습니다. 다른 대수로 넘어갈 때 collect.py의 대수를 수정하세요.
- '첫 화면만', 'API 실패', '수집 실패' 또는 90분 이상 지연 시 공식 사이트 목록을 따로 확인합니다. Actions 성공은 배포 성공만 뜻합니다. 원문·부칙·위원회 대안·일정·심사 단계·관보는 자동 추적하지 않습니다. 입법예고 마감은 원문에서 확인합니다.
- 수집 시각은 원문 등록 시각과 다릅니다. ZIP의 site/index.html은 수집 당시 정적 화면입니다. 실시간 자동 갱신은 배포 후 브라우저에서 새로고침해야 확인됩니다.
- [Pages](https://docs.github.com/en/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages) · [예약 실행](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule) · [의안 접수목록](https://www.data.go.kr/data/15126094/openapi.do)
