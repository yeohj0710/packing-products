# Research window and model usage

**Scope.** The initial twelve packing bundles were produced within a window of **under four hours**. This bounds elapsed time within the observed interval. The interval includes other activity in the same session. It does not measure the difficulty of a theorem, the time spent on one proof or the subsequent review and publication effort.

| Original session, 20 December 2026 (KST) | Observed value |
|---|---:|
| First opening of the Math Magic problem through the last bundle's verification marker | 03:05:51 to 06:57:23 |
| Elapsed interval | 3 h 51 min 32 s |
| Model and effort setting | GPT-6.3 Astra, high |
| Distinct response records | 753 |
| Input tokens, including cache hits | 101,055,745 |
| Cached input tokens | 99,798,908 |
| Uncached input tokens | 1,256,837 |
| Output tokens | 371,142 |
| Research archives | 12 |

The counts cover one originating Codex session, including interleaved work and calls associated with tools. Each recorded response identifier was counted once. Per-response totals agree with the difference in cumulative session counters across the same interval. Uncached input is the difference between the two input rows. Reused context accounts for most recorded input. Output already includes reasoning tokens. These figures cannot be converted directly to GPU time, billing or a weekly quota percentage.

No parallel dispatch of the packing proofs to a second computer or a pool of model workers was identified in the originating session. Unrelated concurrent jobs on a separate computer are excluded. Local check programs and external model inference are distinct. The records do not establish CPU utilization, physical core counts or server-side parallelism. Private logs are not included. The mathematical checks can be rerun separately using [these instructions](REPRODUCE.md).

# 연구 시간과 모델 사용량

처음 만든 증명 자료 12묶음의 작업 구간은 **4시간 이내**입니다. 한국 시각 2026년 12월 20일 03시 05분 51초에 원문을 연 시점부터 06시 57분 23초에 마지막 묶음을 검증했다고 기록한 시점까지 3시간 51분 32초입니다. 중간에 같은 세션에서 다른 업무도 했으므로 수학에 쓴 시간의 상한으로만 제시합니다. 일반 정리 한 편에 걸린 시간은 따로 측정하지 않았습니다. 후속 검토와 논문 작성, 공개 작업은 이 구간 밖입니다.

원 세션은 GPT-6.3 Astra를 high로 설정했습니다. 중복을 제외한 응답 기록 753건에서 캐시를 제외한 입력은 1,256,837토큰, 출력은 371,142토큰입니다. 도구 실행과 다른 업무가 섞여 있어 수학만의 사용량은 분리할 수 없습니다. 캐시로 다시 읽은 입력 99,798,908토큰을 새 입력에 더하지 않았습니다. 각 응답의 사용량을 합친 값과 세션 누적값의 차이가 일치합니다.

다른 컴퓨터에서 동시에 진행한 별도 작업은 수학 연구 인력이나 연산량에 포함하지 않았습니다. 수학 증명을 여러 모델 작업자나 다른 컴퓨터에 나눠 맡긴 기록은 확인하지 못했습니다. 서버 내부 병렬도와 장비 가동률, 주간 한도 소모율은 이 기록으로 알 수 없습니다.
