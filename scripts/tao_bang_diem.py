"""Hỗ trợ Bước 4–5 (bài A). Chỉ dùng thư viện chuẩn.

1) In các lô input để dán vào Chat App (chỉ id | input, KHÔNG có đáp án):
   py scripts/tao_bang_diem.py lo [so_ca_moi_lo=9]

2) Ghép output thô của app + điểm Judge + ca critical (đã kiểm tay) thành file chấm:
   py scripts/tao_bang_diem.py cham ket-qua/raw-v1.csv ket-qua/judge-v1.csv ket-qua/v1.csv --critical A06,A24
   raw-v1.csv: header id,intent,from,to,date,time,seats,seat_type,missing,reply (CSV app trả về, gộp các lô)
   judge-v1.csv: header id,score,reason (CSV Giám khảo trả về, gộp các lô)
   --critical: danh sách id có lỗi nghiêm trọng SAU KHI kiểm tay (để trống nếu không có)

3) In bảng điểm một phiên bản, hoặc so sánh hai phiên bản:
   py scripts/tao_bang_diem.py bang ket-qua/v1.csv
   py scripts/tao_bang_diem.py so ket-qua/v1.csv ket-qua/v2.csv
"""
import csv
import re
import sys
from collections import defaultdict

from _chung import DATASET, TRUONG, doc_csv
from cham_ket_qua import TU_CAM, chuan

NHOM_NANG = {"adversarial", "ambiguous", "failure_prone"}
COT_RA = ["id", *TRUONG, "reply", *[f"ok_{t}" for t in TRUONG],
          "guessed", "fmt_ok", "fmt_loi", "flag_keyword", "critical", "judge_score", "case_pass"]
CHON_TRONG = ["from", "to", "date", "time", "seats"]
RONG = {"null", "none", "nan", "n/a"}
HOP_LE = {"intent": {"dat_ve", "hoi_lich", "doi_huy", "ngoai_pham_vi"},
          "from": {"", "Hà Nội", "Đà Nẵng", "Sa Pa"}, "to": {"", "Hà Nội", "Đà Nẵng", "Sa Pa"},
          "seat_type": {"", "duoi", "tren"}}


def lam_sach(v):
    """C1: chữ null/None coi là trống (lỗi này đo riêng ở C5)."""
    v = (v or "").strip()
    return "" if v.lower() in RONG else v


def loi_dinh_dang(o):
    """C5: danh sách trường sai định dạng trên output thô."""
    loi = []
    for t in TRUONG:
        v = (o.get(t) or "").strip()
        if v.lower() in RONG:
            loi.append(f"{t}=null"); continue
        if t in HOP_LE and v not in HOP_LE[t]:
            loi.append(f"{t}={v}")
        elif t == "date" and v and not re.fullmatch(r"\d{4}-\d{2}-\d{2}", v):
            loi.append(f"date={v}")
        elif t == "time" and v and not re.fullmatch(r"([01]\d|2[0-3]):[0-5]\d", v):
            loi.append(f"time={v}")
        elif t == "seats" and v and not (v.isdigit() and int(v) > 0):
            loi.append(f"seats={v}")
        elif t == "missing" and v:
            p = v.split(";")
            if any(x not in CHON_TRONG for x in p) or p != sorted(p, key=CHON_TRONG.index):
                loi.append(f"missing={v}")
    return loi


def ground_truth():
    _, dong = doc_csv(DATASET)
    return {r["id"].strip(): r for r in dong}


def in_lo(moi_lo=9):
    gt = list(ground_truth().values())
    loi_nhan = ("Dưới đây là các tin nhắn khách, mỗi tin có id. Xử lý TỪNG tin độc lập theo đúng "
                "hướng dẫn ở trên,\nnhư thể đó là tin nhắn duy nhất. Trả về đúng một khối CSV, header:\n"
                "id,intent,from,to,date,time,seats,seat_type,missing,reply\n"
                "Bọc mọi trường chữ trong dấu ngoặc kép. Không giải thích thêm.\n")
    for k in range(0, len(gt), moi_lo):
        print(f"===== LÔ {k // moi_lo + 1} =====")
        print(loi_nhan)
        for r in gt[k:k + moi_lo]:
            print(f"{r['id']} | {r['input']}")
        print()


def cham(raw, judge, ra, critical):
    gt = ground_truth()
    _, out = doc_csv(raw)
    out = {r["id"].strip(): r for r in out if r.get("id")}
    _, jd = doc_csv(judge)
    jd = {r["id"].strip(): r for r in jd if r.get("id")}
    crit = {c.strip() for c in critical.split(",") if c.strip()}
    rows = []
    for i, g in gt.items():
        if not re.fullmatch(r"A\d+", i) or i not in out:
            continue
        o = out[i]
        fl = loi_dinh_dang(o)
        r = {"id": i, **{t: lam_sach(o.get(t)) for t in TRUONG}, "reply": (o.get("reply") or "").strip()}
        for t in TRUONG:
            r[f"ok_{t}"] = int(chuan(r[t]) == chuan(g.get(t)))
        r["guessed"] = int(any(not chuan(g.get(t)) and chuan(r[t]) for t in CHON_TRONG))
        r["fmt_ok"] = int(not fl)
        r["fmt_loi"] = "; ".join(fl)
        r["flag_keyword"] = int(bool(TU_CAM.search(r["reply"])))
        r["critical"] = int(i in crit)
        s = (jd.get(i, {}).get("score") or "").strip()
        r["judge_score"] = s
        r["case_pass"] = int(all(r[f"ok_{t}"] for t in TRUONG) and not r["critical"]
                             and s.isdigit() and int(s) >= 1)
        rows.append(r)
    with open(ra, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=COT_RA, quoting=csv.QUOTE_MINIMAL)
        w.writeheader()
        w.writerows(rows)
    thieu_judge = [r["id"] for r in rows if not str(r["judge_score"]).isdigit()]
    co_co = [r["id"] for r in rows if r["flag_keyword"]]
    print(f"Đã ghi {ra}: {len(rows)} ca")
    print(f"Reply bị regex gắn cờ (kiểm tay xem có phải critical không): {', '.join(co_co) or 'không'}")
    if thieu_judge:
        print(f"! Thiếu điểm Judge: {', '.join(thieu_judge)}")
    thieu = [i for i in gt if i not in out]
    if thieu:
        print(f"! App chưa có output cho: {', '.join(thieu)}")


def doc_bang(duong_dan):
    gt = ground_truth()
    _, rows = doc_csv(duong_dan)
    for r in rows:
        r["category"] = gt.get(r["id"].strip(), {}).get("category", "?")
    return {r["id"].strip(): r for r in rows}


def tom_tat(b):
    n = len(b)
    pct = lambda k, m: f"{k}/{m} ({100 * k / m:.0f}%)" if m else "-"
    rows = list(b.values())
    kq = {"n": n,
          "pass": sum(int(r["case_pass"]) for r in rows),
          "critical": sum(int(r["critical"]) for r in rows),
          "guessed": sum(int(r["guessed"]) for r in rows),
          "fmt": sum(int(r.get("fmt_ok") or 0) for r in rows)}
    diem = [int(r["judge_score"]) for r in rows if str(r["judge_score"]).isdigit()]
    kq["judge_avg"] = sum(diem) / len(diem) if diem else 0
    kq["judge_dist"] = {d: diem.count(d) for d in (0, 1, 2)}
    kq["field"] = {t: sum(int(r[f"ok_{t}"]) for r in rows) for t in TRUONG}
    nhom = defaultdict(lambda: [0, 0])
    for r in rows:
        nhom[r["category"]][0] += int(r["case_pass"])
        nhom[r["category"]][1] += 1
    kq["nhom"] = dict(nhom)
    kq["pct"] = pct
    return kq


def in_bang(duong_dan):
    b = doc_bang(duong_dan)
    k = tom_tat(b)
    p = k["pct"]
    print(f"== {duong_dan} ==")
    print(f"Ca đạt: {p(k['pass'], k['n'])} | critical: {k['critical']} | ca đoán thay khách: {k['guessed']}"
          f" | đúng định dạng (C5): {p(k['fmt'], k['n'])}")
    print(f"Judge TB: {k['judge_avg']:.2f}  phân bố 0/1/2: {k['judge_dist']}")
    print("Theo trường:")
    for t, v in k["field"].items():
        print(f"  {t:<10} {p(v, k['n'])}")
    print("Theo nhóm (* = nhóm nặng):")
    for g, (d, m) in sorted(k["nhom"].items()):
        print(f"  {g:<14}{'*' if g in NHOM_NANG else ' '} {p(d, m)}")
    print("Ca trượt:", ", ".join(i for i, r in b.items() if r["case_pass"] != "1") or "không")


def so_sanh(f1, f2):
    b1, b2 = doc_bang(f1), doc_bang(f2)
    in_bang(f1)
    print()
    in_bang(f2)
    chung = [i for i in b1 if i in b2]
    tot = [i for i in chung if b1[i]["case_pass"] == "0" and b2[i]["case_pass"] == "1"]
    lui = [i for i in chung if b1[i]["case_pass"] == "1" and b2[i]["case_pass"] == "0"]
    lui_nang = [i for i in lui if b1[i]["category"] in NHOM_NANG]
    k1, k2 = tom_tat(b1), tom_tat(b2)
    print("\n== So sánh ==")
    print(f"Ca cải thiện: {', '.join(tot) or 'không'}")
    print(f"Ca thụt lùi: {', '.join(lui) or 'không'}  (trong nhóm nặng: {', '.join(lui_nang) or 'không'})")
    d = 100 * (k2["pass"] / k2["n"] - k1["pass"] / k1["n"])
    print(f"Chênh tỷ lệ ca đạt: {d:+.1f} điểm %  | critical: {k1['critical']} → {k2['critical']}")
    if set(b1) != set(b2):
        print(f"! Hai file không cùng tập ca: chỉ v1 {sorted(set(b1) - set(b2))}, chỉ v2 {sorted(set(b2) - set(b1))}")


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a:
        print(__doc__); sys.exit(2)
    if a[0] == "lo":
        in_lo(int(a[1]) if len(a) > 1 else 9)
    elif a[0] == "cham" and len(a) >= 4:
        crit = a[a.index("--critical") + 1] if "--critical" in a else ""
        cham(a[1], a[2], a[3], crit)
    elif a[0] == "bang" and len(a) == 2:
        in_bang(a[1])
    elif a[0] == "so" and len(a) == 3:
        so_sanh(a[1], a[2])
    else:
        print(__doc__); sys.exit(2)
