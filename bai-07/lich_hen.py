import random
import timeit


def check_code(code):
    """Có sẵn. Mã hẹn dạng VM và 4 chữ số; trả mã viết hoa."""
    c = code.strip().upper()
    if len(c) != 6 or c[:2] != "VM" or not c[2:].isdigit():
        raise ValueError("Mã hẹn phải có dạng VM và 4 chữ số")
    return c


def check_time(text):
    """Có sẵn. Giờ khám HH:MM từ 07:00 đến 17:00."""
    t = text.strip()
    if not (len(t) == 5 and t[2] == ":" and t[:2].isdigit() and t[3:].isdigit()) or int(t[3:]) > 59 \
            or not "07:00" <= t <= "17:00":
        raise ValueError("Giờ khám phải có dạng HH:MM từ 07:00 đến 17:00")
    return t


class ScheduleV1:
    """Giải pháp 1: thêm vào cuối rồi xếp lại cả lịch. Lỗi: mã sai, mã trùng ("Mã hẹn đã có: <mã>"), giờ sai, lịch trống ("Không còn lịch hẹn")."""

    def __init__(self, items=()):
        self._lich = list(items)
        self._ma_da_co = {ma for _, ma in self._lich}

    def _validate(self, code, time_text):
        """Kiểm tra và chuẩn hóa mã hẹn, trùng mã, giờ khám."""
        ma = check_code(code)
        if ma in self._ma_da_co:
            raise ValueError(f"Mã hẹn đã có: {ma}")
        gio = check_time(time_text)
        return (gio, ma)

    def add(self, code, time_text):
        """Thêm lịch hẹn; trả vị trí (đếm từ 1) của lịch hẹn trong lịch đã xếp."""
        cap = self._validate(code, time_text)
        self._lich.append(cap)
        self._ma_da_co.add(cap[1])
        # Xếp lại toàn bộ lịch bằng Selection sort
        n = len(self._lich)
        for i in range(n - 1):
            vi_tri_nho = i
            for j in range(i + 1, n):
                if self._lich[j] < self._lich[vi_tri_nho]:
                    vi_tri_nho = j
            if vi_tri_nho != i:
                self._lich[i], self._lich[vi_tri_nho] = self._lich[vi_tri_nho], self._lich[i]
        return self._lich.index(cap) + 1

    def pop_next(self):
        """Lấy ra lịch hẹn sớm nhất; trả (giờ, mã)."""
        if not self._lich:
            raise ValueError("Không còn lịch hẹn")
        cap = self._lich.pop(0)
        self._ma_da_co.remove(cap[1])
        return cap

    def snapshot(self):
        """List (giờ, mã) theo thứ tự khám (bản chép)."""
        return list(self._lich)


class ScheduleV2(ScheduleV1):
    """Giải pháp 2: cùng giao diện ScheduleV1, nhưng không được xếp lại cả lịch ở mỗi lần thêm."""

    def add(self, code, time_text):
        """Thêm lịch hẹn; trả vị trí (đếm từ 1) của lịch hẹn trong lịch đã xếp."""
        cap = self._validate(code, time_text)
        # Tìm vị trí chèn bằng tìm kiếm nhị phân trên lịch luôn giữ sẵn thứ tự
        trai, phai = 0, len(self._lich)
        while trai < phai:
            giua = (trai + phai) // 2
            if self._lich[giua] < cap:
                trai = giua + 1
            else:
                phai = giua
        self._lich.insert(trai, cap)
        self._ma_da_co.add(cap[1])
        return trai + 1


def switch(schedule, which):
    """Tạo lịch của giải pháp which ("1" hoặc "2") với đúng dữ liệu hiện có."""
    if which == "1":
        return ScheduleV1(schedule.snapshot())
    if which == "2":
        return ScheduleV2(schedule.snapshot())
    raise ValueError("Giải pháp phải là 1 hoặc 2")


def make_schedule(kind=ScheduleV2):
    """Có sẵn. Lịch mẫu 4 lịch hẹn."""
    s = kind()
    for code, time in (("VM1001", "08:30"), ("VM1002", "07:45"), ("VM1003", "10:15"), ("VM1004", "08:30")):
        s.add(code, time)
    return s


def benchmark(sizes=(100, 200, 400)):
    """Mỗi n một dòng (n, ms giải pháp 1, ms giải pháp 2): thêm n lịch hẹn ngẫu nhiên (hạt giống 7)."""
    ket_qua = []
    for n in sizes:
        rng = random.Random(7)
        cap_mau = [
            (f"VM{k:04d}", f"{rng.randint(7, 16):02d}:{rng.randint(0, 59):02d}")
            for k in range(n)
        ]

        def chay_v1():
            lich = ScheduleV1()
            for ma, gio in cap_mau:
                lich.add(ma, gio)

        def chay_v2():
            lich = ScheduleV2()
            for ma, gio in cap_mau:
                lich.add(ma, gio)

        ms_v1 = timeit.timeit(chay_v1, number=1) * 1000
        ms_v2 = timeit.timeit(chay_v2, number=5) / 5 * 1000
        ket_qua.append((n, ms_v1, ms_v2))
    return ket_qua