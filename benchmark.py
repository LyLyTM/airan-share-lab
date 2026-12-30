"""In 6 bảng kiểm toán từ số trong abstract arXiv:2612.47152."""
from fractions import Fraction

import airan_lab as a


def pct(fr):
    return f"{float(fr) * 100:.2f}%"


print("Bảng 1 — Tam giác KV/user/context")
print(f"  KV pool {float(a.KV_RATIO)}x | user {a.user_ratio()}x | "
      f"context {a.CONTEXT_RATIO}x")
print(f"  Nhu cầu KV nếu lấp đầy: {a.kv_demand_ratio()}x > pool "
      f"{float(a.KV_RATIO)}x (thiếu {float(a.kv_demand_ratio() / a.KV_RATIO):.3f}x)")
print(f"  Lấp đầy context tối đa mỗi user: {pct(a.max_fill_fraction())}")

print("Bảng 2 — Ba baseline khác nhau, không ghép được")
print("  KV/user/context: so MIG | điện: so MostAllocated | "
      "server: so always-on (mô phỏng)")
lo, hi = a.naive_power_per_user()
print(f"  Ghép máy móc điện/user = {pct(lo)}-{pct(hi)} là KHÔNG hợp lệ")

print("Bảng 3 — Điện giảm 28-44%")
lo, hi = a.remaining(a.POWER_CUT)
print(f"  Còn lại {pct(lo)}-{pct(hi)}, dải rộng "
      f"{pct(a.range_width(a.POWER_CUT))}, không in mức tải/W tuyệt đối")

print("Bảng 4 — Server hoạt động giảm 13-76% (mô phỏng)")
lo, hi = a.remaining(a.SERVER_CUT)
print(f"  Còn lại {pct(lo)}-{pct(hi)} (hai đầu chênh {float(hi / lo):.3f}x), "
      f"dải {pct(a.range_width(a.SERVER_CUT))}")
for u in (Fraction(10, 100), Fraction(24, 100), Fraction(50, 100),
          Fraction(87, 100)):
    print(f"  Tải {pct(u)}: trần giảm khi đóng gói hoàn hảo "
          f"{pct(a.max_server_cut(u))}")
print(f"  Cặp nguyên nhỏ nhất cho -76%: tắt "
      f"{a.smallest_exact_server_cut()[0]}/{a.smallest_exact_server_cut()[1]} server")

print("Bảng 5 — Lưới user nhân đôi làm mờ tỉ lệ thật")
lo, hi = a.mig_capacity_ratio_bounds()
print(f"  Nếu MIG trượt ở 32: tỉ lệ user thật trong "
      f"[{float(lo):.4f}x, {float(hi):.4f}x] khi ARISE đúng 64")

print("Bảng 6 — User nhiều chưa chắc throughput cao")
for rate in (Fraction(1, 4), Fraction(1, 2), Fraction(1)):
    print(f"  Tốc độ mỗi user {float(rate)}x -> tổng throughput "
          f"{a.total_throughput_ratio(rate)}x")
print(f"  KV của MIG tối đa {pct(a.mig_kv_share_ceiling())} pool ARISE; "
      "abstract không in token/s, độ trễ, hay metric RAN")
