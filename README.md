<p align="center">
  <a href="README.md"><img alt="한국어 (현재 문서)" src="https://img.shields.io/badge/%ED%95%9C%EA%B5%AD%EC%96%B4-%ED%98%84%EC%9E%AC%20%EB%AC%B8%EC%84%9C-1f6feb?style=for-the-badge"></a>
  <a href="README.en.md"><img alt="English" src="https://img.shields.io/badge/English-Read%20in%20English-6e7681?style=for-the-badge"></a>
</p>

# AutoCompat Framework (zzap--Bootleg-)

### ⚠️ IMPORTANT NOTICE / DISCLAIMER

- **Original Author:** Solid-Rhoads
- **Original Repository:** AutoCompat-Framework
- **Original Link:** https://github.com/Solid-Rhoads/AutoCompat-Framework
- **License:** MIT (Copyright (c) 2025 Solid-Rhoads — see `LICENSE`)

1. **Reflection & Take-Downs:** I deeply reflect on the ECOT incident. As an AI-assisted "vibe coder," I will immediately delete files if the original authors ask.
2. **No Re-Distribution:** These ported builds are unverified, temporary fixes. Please do NOT re-upload or share them anywhere else.
3. **Do Not Pester Original Authors:** Never report bugs or pester original modders regarding issues from my unofficial ports.
4. **Full Credit & Respect:** I will always credit original creators on GitHub and prioritize their decisions above all else.
5. **Support Original Creators:** Instead of using my ports, please visit the original authors' Forge pages to leave kind words or tips.

---

## 변경 이력

전체 변경 이력 3개는 [`changelog/`](changelog/) 폴더에 10개씩 나눠 있습니다 (번호가 클수록 최신, 최신 파일: [`CHANGELOG-001.md`](changelog/CHANGELOG-001.md)). 릴리즈별 요약은 [Releases](../../releases).

현재 기준 **SPT 5.0**. 서버 전용입니다.

SPT 4.1용 이전 판 소스는 [`4.1` 브랜치](https://github.com/danyhappy564-cmyk/AutoCompat-Framework-zzap--Bootleg-/tree/refs/heads/4.1)에 있습니다.

## 이 모드가 하는 일

다른 모드(무기·부품·탄약)를 여러 개 쓰면 "모드 A 무기에 모드 B 스코프나 탄이 안 꽂히는" 문제가 생깁니다.
이 모드는 서버가 켜질 때 한 번 모든 모드 아이템을 훑어서 **칸의 허용 목록에 자동으로 넣어 줍니다.**

- 같은 구경의 모드 탄을 모드 무기의 약실(Chambers)과 모드 탄창(Cartridges)에 추가
- 기본 부품이 들어가는 칸에 그 부품을 복제해서 만든 모드 부품도 추가
- (옵션) 기본 부품의 "같이 못 다는 부품" 목록을 복제본에도 상속
- (옵션) `ManualAdd`로 직접 지정한 조합 강제 추가

복제 원본은 ① 이름이 같은 기본 아이템 ② (`modFileParsing`) 다른 모드 폴더의 JSON 안 `itemTplToClone`/`clone` 순서로 찾습니다.

## 설치

릴리즈의 `AutoCompatFramework-2.0.0.zip`을 SPT 폴더에 풀어 주세요.

| 파일 | 위치 |
|---|---|
| `AutoCompatFramework.dll`, `config/`, `data/` | `SPT_Runtime/user/mods/AutoCompatFramework/` |

서버 콘솔에 `AutoCompatFramework Summary`가 나오면 동작한 것입니다.

## 설정 (`config/config.jsonc`)

| 키 | 기본값 | 뜻 |
|---|---|---|
| `enabled` | `true` | 모드 켜기 |
| `verboseLogging` | `false` | 무엇을 어디에 넣었는지 서버 로그에 전부 적기 |
| `modFileParsing` | `true` | 복제 원본을 못 찾으면 다른 모드의 JSON에서 찾기(서버를 켤 때 한 번만 읽음) |
| `inheritBaseConflicts` | `false` | 기본 부품의 충돌 목록을 복제본에도 적용 |
| `inheritCloneConflicts` | `false` | 다른 복제본의 충돌 목록도 적용 |
| `VoidConflicts` | 1개 | 충돌을 물려받지 않을 아이템 |
| `ManualAdd` | 비어 있음 | 직접 지정하는 조합(`attachmentIds`, `targetItemIds`) |
| `whitelist` / `blacklist` | 비어 있음 / 목록 있음 | 전용 칸 제한 무시 / 처리에서 빼기 |

설치된 모드 목록이 바뀌면 캐시(`cache/cache.json`)를 자동으로 새로 만듭니다. 안 맞는 조합이 있으면 `verboseLogging`을 켜고 서버 로그를 확인하세요.

## 원작과 다른 점

- 원작은 TypeScript이고, 이 저장소는 같은 계산을 C#으로 다시 쓴 것입니다.
- 기본 아이템 목록(`data/vanillaItems.json`)을 SPT 5.0 자료로 다시 뽑았습니다. 옛 목록이면 5.0의 새 무기·부품·탄약이 모드 아이템으로 잘못 분류됩니다.
- `ManualAdd`에서 표준 칸 이름이 대상에 없으면 복제 원본 기반 추론 → `mod_tactical` → 첫 칸 순으로 찾고, 끝내 없으면 경고를 남깁니다.

## 빌드

```
dotnet build AutoCompatFramework.csproj -c Release
```

`release/AutoCompatFramework-<버전>.zip`이 만들어집니다. 게임 설치 없이 빌드됩니다.

기본 아이템 목록은 `tools/vanilla_items.py <SPT_Data/database/templates/items.json> --write`로 다시 만듭니다.
