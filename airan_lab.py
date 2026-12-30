"""Kiểm toán định lượng abstract arXiv:2612.47152 (ARISE).

Chỉ dùng số trong abstract chính thức (nộp 29/12/2026): KV cache lớn
hơn 6,3x, 64 user đồng thời so với MIG bão hòa trên 16, context lớn
hơn 4x, điện giảm 28-44% so với MostAllocated, server hoạt động giảm
13-76% trong mô phỏng so với always-on. Số hữu tỉ chính xác bằng
Fraction; mọi mô hình đồ chơi đều ghi rõ là tự dựng.
"""
from fractions import Fraction

KV_RATIO = Fraction(63, 10)          # 6,3x
USERS_ARISE = 64
USERS_MIG_SATURATION = 16            # "saturates beyond 16"
CONTEXT_RATIO = Fraction(4)
POWER_CUT = (Fraction(28, 100), Fraction(44, 100))
SERVER_CUT = (Fraction(13, 100), Fraction(76, 100))


def user_ratio():
    """64/16 = 4x user, nếu 16 là sức chứa thật của MIG."""
    return Fraction(USERS_ARISE, USERS_MIG_SATURATION)


def kv_demand_ratio():
    """Nhu cầu KV nếu mọi user dùng hết context: user x context.

    (64 user x 4x context) / (16 user x 1x context) = 16x, trong khi
    pool KV chỉ lớn hơn 6,3x.
    """
    return user_ratio() * CONTEXT_RATIO


def max_fill_fraction():
    """Tỉ lệ lấp đầy context tối đa để ba số 6,3x/4x/4x cùng đúng.

    KV mỗi user tăng 6,3/4 = 1,575x; context tăng 4x nên nếu baseline
    MIG lấp đầy 100% thì phía ARISE chỉ lấp tối đa 1,575/4 = 39,375%
    context của mỗi user (khi cả 64 user cùng hoạt động), trừ khi có
    chia sẻ/nén KV hoặc ba số đo ở cấu hình khác nhau.
    """
    return (KV_RATIO / user_ratio()) / CONTEXT_RATIO


def remaining(cut_range):
    """Phần còn lại sau khi giảm: (1 - max, 1 - min)."""
    lo, hi = cut_range
    return (1 - hi, 1 - lo)


def range_width(cut_range):
    lo, hi = cut_range
    return hi - lo


def naive_power_per_user():
    """Phép chia KHÔNG hợp lệ: điện so với MostAllocated, user so với MIG.

    Nếu ghép máy móc: (0,56..0,72)/4 = 0,14..0,18 điện mỗi user. Hai
    baseline khác nhau nên con số này không suy ra được từ abstract.
    """
    lo, hi = remaining(POWER_CUT)
    return (lo / user_ratio(), hi / user_ratio())


def max_server_cut(utilization):
    """Trần giảm server khi đóng gói hoàn hảo ở mức tải u: 1 - u.

    Giảm 76% đòi hỏi u <= 24%; giảm 13% tương thích u tới 87%. Dải
    13-76% vì thế có thể chủ yếu phản ánh mức tải, không chỉ thuật toán.
    """
    return 1 - utilization


def smallest_exact_server_cut():
    """Cặp nguyên nhỏ nhất cho đúng -76%: tắt 19/25, còn 6/25 server."""
    for total in range(1, 1000):
        for off in range(total + 1):
            if Fraction(off, total) == SERVER_CUT[1]:
                return off, total
    raise AssertionError


def mig_capacity_ratio_bounds():
    """Nếu lưới thử user nhân đôi (16, 32, 64) thì tỉ lệ thật bị chặn.

    MIG qua 16, trượt 32 -> sức chứa thật 16..31; ARISE qua 64 (có thể
    là trần lưới thử) -> tỉ lệ user thật trong [64/31, 64/16] nếu ARISE
    đúng 64, và còn cao hơn nếu ARISE chưa chạm trần. Abstract không
    in lưới thử hay định nghĩa "bão hòa".
    """
    return (Fraction(USERS_ARISE, 31), Fraction(USERS_ARISE, 16))


def total_throughput_ratio(per_user_rate_ratio):
    """Tổng throughput = user x tốc độ mỗi user.

    4x user ở 1/4 tốc độ mỗi user cho tổng throughput bằng baseline;
    abstract không in token/s mỗi user hay độ trễ ở 64 user.
    """
    return user_ratio() * per_user_rate_ratio


def mig_kv_share_ceiling():
    """Phần KV của MIG tối đa theo tỉ lệ pool: 1/6,3 = 15,87% pool ARISE."""
    return 1 / KV_RATIO
