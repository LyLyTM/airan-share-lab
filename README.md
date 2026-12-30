# airan-share-lab

Kiểm toán định lượng abstract arXiv:2612.47152 — *ARISE: AI-RAN
Infrastructure Sharing and Elastic Orchestration* (Niloofar Mohamadi,
Reshma Prasad, Alessandro Vacca, Stefano Maxenti, Salvatore D'Oro,
Leonardo Bonati, Antonio Capone, Michele Polese, Tommaso Melodia, nộp
29/12/2026). Chỉ đọc abstract chính thức, không chạy hệ thống gốc; số
hữu tỉ chính xác bằng `Fraction` cộng đồ chơi tự dựng, thư viện chuẩn
thuần.

## Khẳng định gốc trong abstract

ARISE là framework quản lý tài nguyên AI-RAN ba lớp: orchestration,
chia sẻ hạ tầng GPU động/tinh/vi mô có cách ly, và thuật toán đặt chỗ
"fast, near-optimal" tiết kiệm năng lượng. Kiểm chứng bằng prototype
cụm GPU nhiều node nối testbed 5G riêng (RU thương mại, smartphone) và
mô phỏng quy mô lớn. Headline: LLM đồng vị trí có KV cache **lớn hơn
6,3x**, duy trì **64 user** suy luận đồng thời trong khi chia sẻ MIG
bão hòa trên **16**, context **lớn hơn 4x**, "without degrading RAN
performance", điện giảm **28–44%** so với scheduler Kubernetes
`MostAllocated`; mô phỏng quy mô lớn giảm số server hoạt động
**13–76%** so với always-on tùy tải. Abstract không in mô hình/kích
thước GPU hay LLM, KV/context tuyệt đối (GB/token), token/s hay độ trễ
mỗi user, metric RAN nào, điện tuyệt đối (W), mức tải ứng với hai đầu
dải, profile MIG, tỉ lệ vi phạm cách ly, hay khoảng cách tới tối ưu
của thuật toán "near-optimal".

## Phát hiện

- **Tam giác 6,3x/4x/4x không tự khớp nếu lấp đầy:** 64 user × context
  4x cần KV gấp 16 lần 16 user × context 1x, trong khi pool chỉ lớn
  hơn 6,3x (thiếu 2,54x). KV mỗi user tăng 1,575x nên nếu baseline
  lấp đầy, mỗi user phía ARISE chỉ lấp tối đa **39,375%** context khi
  cả 64 user cùng chạy — trừ khi có chia sẻ/nén KV, context không lấp
  đầy, hoặc ba số đo ở cấu hình khác nhau. Abstract không nói rõ.
- **Ba baseline khác nhau cho ba nhóm số:** KV/user/context so với
  MIG, điện so với `MostAllocated`, server so với always-on trong mô
  phỏng. Ghép máy móc ra "điện mỗi user còn 14–18%" là không hợp lệ;
  không có mẫu số chung để nhân các headline với nhau.
- **Dải server 13–76% chủ yếu có thể là mức tải:** còn lại 87% tới
  24% (hai đầu chênh 3,625x). Đóng gói hoàn hảo ở tải u giảm tối đa
  1−u server: −76% đòi hỏi tải ≤24%, −13% tương thích tải tới 87%.
  Baseline always-on là mốc yếu nhất có thể; −76% nguyên nhỏ nhất là
  tắt 19/25 server, mà quy mô mô phỏng không in.
- **Dải điện 28–44% không gắn mức tải:** còn lại 56–72%, rộng 16
  điểm; không biết đầu nào ứng tải nào, không W tuyệt đối, và baseline
  là một scheduler đặt chỗ chứ không phải MIG của phần còn lại.
- **"Bão hòa trên 16" và 64 đều là lũy thừa hai:** nếu lưới thử nhân
  đôi (16/32/64) và MIG trượt ở 32, sức chứa thật của MIG là 16–31
  nên tỉ lệ user thật chỉ trong [2,06x; 4,00x] khi ARISE đúng 64; 64
  cũng có thể là trần lưới thử. Định nghĩa "bão hòa/duy trì" không in.
- **Nhiều user chưa chắc throughput cao:** 4x user ở 1/4 tốc độ mỗi
  user cho tổng throughput bằng baseline. Abstract không in token/s,
  độ trễ, hay SLO nào ở 64 user.
- **Phía RAN không một con số:** động cơ là độ tin cậy RAN nhưng
  "without degrading" không kèm metric, biên tương đương, hay độ phân
  tán; "near-optimal" không khoảng cách tối ưu, "isolation by
  construction" không tỉ lệ vi phạm. KV của MIG suy ra tối đa 15,87%
  pool ARISE — phần lãng phí phân vùng cứng là thật, nhưng độ lớn
  tuyệt đối không đọc được.

## Chạy

```bash
python3 -m unittest -v   # 11 test
python3 benchmark.py     # 6 bảng
```

## English summary

Quantitative audit of the arXiv:2612.47152 abstract (ARISE): exact
rational arithmetic showing the 6.3x KV / 4x users / 4x context
triangle implies at most 39.375% context fill at full concurrency,
three different baselines that cannot be combined, load-driven
13–76% server and 28–44% power ranges, power-of-two test-grid
ambiguity in the 64-vs-16 user claim, and zero RAN-side numbers.
Abstract only; no original system run.
