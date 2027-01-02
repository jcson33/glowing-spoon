import streamlit as st
import difflib
import unicodedata
import urllib.parse
import requests
import pandas as pd
import numpy as np
import datetime
import time
import base64
import hashlib
import hmac
import json
import os
import re
import sys
import html
import io
import threading
import difflib
import unicodedata
import zipfile
from concurrent.futures import ThreadPoolExecutor
from zoneinfo import ZoneInfo
from datetime import datetime as dt

st.set_page_config(
    page_title="내 주식",
    page_icon="📊",
    layout="wide"
)

# 폰에서 종목이 첫 화면에 보이도록 위쪽을 줄임
st.markdown("""<style>
[data-testid="stMainBlockContainer"],.block-container{padding:3.4rem 1rem 7rem;max-width:900px}
[data-testid="stElementToolbar"]:has(+ * .vega-embed),[class*="st-key-chart_"] [data-testid="stElementToolbar"]{display:none}
[class*="st-key-chart_"]{gap:.2rem}
[data-stale="true"],[data-stale="true"] *{transition:none!important}
[data-stale="true"]{opacity:1!important}
[class*="st-key-starbox_"]{margin:0 0 -50px auto!important;align-self:flex-end;width:auto!important;height:34px;position:relative;z-index:3}[class*="st-key-starbox_"] button{min-height:34px!important;height:34px;padding:0 11px!important;border-radius:9px!important}[class*="st-key-starbox_"] button p{font-size:14px!important}
[class*="st-key-card_"]{scroll-margin-top:70px;position:relative;border-top:1px solid #94a3b855}
[class*="st-key-card_"] [data-testid="stElementContainer"]:has(.stButton),[class*="st-key-card_"] .stElementContainer:has(.stButton){position:absolute!important;inset:0;z-index:2;width:100%!important;height:100%}
[class*="st-key-card_"] .stButton,[class*="st-key-card_"] .stButton>*{height:100%;width:100%}
[class*="st-key-card_"] .stButton button{height:100%;width:100%;opacity:0;cursor:pointer}
[data-testid="stLayoutWrapper"]:has(>.st-key-home_link){height:0!important;margin-bottom:-1rem;overflow:visible}
html,body,.stApp,[data-testid="stAppViewContainer"],[data-testid="stMain"]{overflow-x:hidden!important;overscroll-behavior-x:none}.stApp{touch-action:pan-y}
input,select,textarea{font-size:16px!important}
[class*="st-key-face_in"],[class*="st-key-face_js"]{position:absolute!important;width:1px!important;height:1px!important;overflow:hidden;opacity:0;pointer-events:none}
[class*="st-key-solo_page"]{touch-action:pan-y;overflow-x:hidden!important;position:fixed!important;inset:0;z-index:999991;background:#fff;overflow-y:auto;overscroll-behavior:contain;width:auto!important;height:auto!important;max-width:none!important;box-sizing:border-box;flex-wrap:nowrap!important;gap:6px!important;padding:12px max(12px,calc(50vw - 560px)) 84px}
[class*="st-key-solo_page"]>*{flex-shrink:0!important}[class*="st-key-solo_page"] iframe,[class*="st-key-solo_page"] [data-testid=stElementContainer]:has(>iframe),[class*="st-key-solo_page"] :has(>iframe){flex:none!important;height:calc(100dvh - 204px)!important;min-height:380px!important;display:block}
[class*="st-key-solo_page"] [data-testid=stElementContainer]:has(.solo_hide),[class*="st-key-solo_page"]>[data-testid=stLayoutWrapper]:has(.solo_hide){position:absolute!important;left:0;top:0;width:0!important;height:0!important;overflow:hidden}
[class*="st-key-solo_page"]::after{content:"";position:fixed;left:0;right:0;bottom:0;height:76px;background:#fff;border-top:1px solid #ecece8}
[class*="st-key-solo_back"],[class*="st-key-solo_next"]{position:fixed!important;bottom:12px;z-index:999992;width:auto!important}[class*="st-key-solo_back"]{left:16px}[class*="st-key-solo_next"]{left:112px}
:is([class*="st-key-solo_back"],[class*="st-key-solo_next"]) button{min-height:52px;padding:0 18px;border-radius:26px;border:1px solid #dcdcd7;background:#fff;box-shadow:0 4px 14px rgb(0 0 0/.18);white-space:nowrap}:is([class*="st-key-solo_back"],[class*="st-key-solo_next"]) button p{font-size:17px;font-weight:700;color:#8a6a2c}
[class*="st-key-solo_next"] button,[class*="st-key-solo_next"] button:is(:hover,:focus,:active){background:#c9a866!important;border-color:#c9a866!important}[class*="st-key-solo_next"] button p{color:#17130a}
.st-key-home_link{position:fixed!important;left:16px;bottom:16px;z-index:90;width:auto!important}.st-key-home_link>*,.st-key-home_link [data-testid=stElementContainer]{width:auto!important}
.st-key-home_link a{min-height:52px!important;padding:0 22px 0 18px!important;border-radius:26px!important;border:1px solid #dcdcd7!important;background:#fff!important;box-shadow:0 4px 14px rgb(0 0 0/.18)}.st-key-home_link a p{font-size:17px!important;font-weight:700;color:#8a6a2c}
[data-testid="stLayoutWrapper"]:has(>.st-key-shot_box){height:0!important;margin-bottom:-1rem;overflow:visible;z-index:5;pointer-events:none}
.st-key-shot_box{height:34px!important;align-items:flex-end}.st-key-shot_box>*,.st-key-shot_box [data-testid=stElementContainer]{width:auto!important}
.st-key-shot_box button{min-height:34px;padding:2px 12px;pointer-events:auto;white-space:nowrap}
[class*="st-key-card_sum"],[class*="st-key-card_acc"]{border-top:0!important}[class*="st-key-card_acc"]{margin-top:6px}
[class*="st-key-menu_"] button{border:0!important;background:none!important;padding:4px 8px!important;min-height:36px;border-radius:0!important}
[class*="st-key-menu_"] button p{font-size:15px;opacity:.65}[class*="st-key-menu_"] button:is([data-testid*="Active"],[aria-checked=true]){border-bottom:2px solid #c9a866!important}[class*="st-key-menu_"] button:is([data-testid*="Active"],[aria-checked=true]) p{opacity:1;font-weight:700}
[class*="st-key-menu_"] [data-testid=stButtonGroup]>div,[class*="st-key-menu_"] [data-testid=stButtonGroup]{gap:2px 4px!important}[class*="st-key-menu_"] [role=radiogroup]{flex-wrap:nowrap!important;overflow-x:auto;scrollbar-width:none}
@media(max-width:720px){[class*="st-key-menu_"] button{padding:4px 3px!important;min-width:0!important;flex:0 0 auto}[class*="st-key-menu_"] button p{font-size:13.5px;letter-spacing:-.4px}}
[class*="st-key-card_"]:has(button:active){background:#94a3b822}
[data-testid="stTabs"] [role="tab"] p{font-size:18px!important;font-weight:700}
.stButton button[kind="primary"],[data-testid="stBaseButton-primaryFormSubmit"],[data-testid="stBaseButton-primary"]{background:#c9a866!important;border-color:#c9a866!important;color:#17130a!important;font-weight:700}
[class*="st-key-card_"]:has(button:focus-visible){outline:2px solid #c9a866;border-radius:8px}
</style>""", unsafe_allow_html=True)

APP_KEY = st.secrets.get("APP_KEY", "")
APP_SECRET = st.secrets.get("APP_SECRET", "")
# 저장된 목록을 잠그는 열쇠. 한국투자증권 키를 새로 받았을 때 옛날 APP_SECRET을 여기에 두면 저장된 것이 그대로 열림
DATA_KEY = str(st.secrets.get("DATA_KEY", "")).strip()
BASE_URL = "https://openapi.koreainvestment.com:9443"

# ═══════════════════════════════════════════════════════════
#   기술지표 계산
# ═══════════════════════════════════════════════════════════
def calc_bollinger(closes, period=20, mult=3):
    closes = np.asarray(closes, dtype=float)
    n = len(closes)
    mid = np.full(n, np.nan)
    upper = np.full(n, np.nan)
    lower = np.full(n, np.nan)
    for i in range(period - 1, n):
        window = closes[i - period + 1:i + 1]
        m = window.mean()
        s = window.std()
        mid[i] = m
        upper[i] = m + mult * s
        lower[i] = m - mult * s
    return mid, upper, lower

def calc_ema(arr, period):
    arr = np.asarray(arr, dtype=float)
    k = 2 / (period + 1)
    out = np.full(len(arr), np.nan)
    seed_done = False
    for i in range(len(arr)):
        if np.isnan(arr[i]):
            continue
        if not seed_done:
            window = arr[i - period + 1:i + 1] if i >= period - 1 else arr[:0]
            if len(window) == period and not np.isnan(window).any():
                out[i] = window.mean()
                seed_done = True
        else:
            out[i] = arr[i] * k + out[i - 1] * (1 - k)
    return out

def calc_macd(closes):
    closes = np.asarray(closes, dtype=float)
    e12 = calc_ema(closes, 12)
    e26 = calc_ema(closes, 26)
    macd = e12 - e26
    sig = calc_ema(macd, 9)
    hist = macd - sig
    return macd, sig, hist

# ═══════════════════════════════════════════════════════════
#   KIS API 클라이언트
# ═══════════════════════════════════════════════════════════
# 순위 조회를 나누는 가격대
BANDS = [(0, 1999), (2000, 4999), (5000, 9999), (10000, 19999), (20000, 49999), (50000, 99999), (100000, 9999999)]
FUNDS = ("KODEX", "TIGER", "KBSTAR", "RISE", "ACE ", "SOL ", "HANARO", "ARIRANG", "PLUS ", "KOSEF", "KIWOOM ", "TIMEFOLIO",
         "TIME ", "WON ", "1Q ", "BNK ", "FOCUS ", "히어로즈", "마이티", "에셋플러스", "KoAct", "UNICORN", "파워 ", "TREX", "VITA ", "ITF ")

def is_fund(name):
    """ETF, ETN, 스팩은 뺌"""
    return name.startswith(FUNDS) or name.endswith("ETN") or " ETN" in name or "스팩" in name

def num(v):
    try:
        return float(v or 0)
    except ValueError:
        return 0.0

@st.cache_resource
def token_box(key):
    """인증 토큰만 기억함. 프로그램을 새로 올려도 옛날 KISClient가 남아 있지 않게"""
    return {"token": None, "time": 0, "lock": threading.Lock()}

def get_kis_client():
    return KISClient({"APP_KEY": APP_KEY, "APP_SECRET": APP_SECRET, "BASE_URL": BASE_URL})

NEWS_NAMES = {"LG씨엔에스": "LG CNS", "삼성에스디에스": "삼성SDS", "두산에너빌리티": "두산에너", "한화에어로스페이스": "한화에어로", "POSCO홀딩스": "포스코홀딩스", "NAVER": "네이버", "에코프로머티": "에코프로머티리얼즈"}  # 뉴스에서 부르는 이름

class KISClient:
    def __init__(self, cfg):
        self.cfg = cfg
        self.box = token_box(hashlib.sha256(f"{cfg['APP_KEY']}|{cfg['APP_SECRET']}".encode()).hexdigest())
        self.last_error = ""
        self.lock = self.box["lock"]

    token = property(lambda self: self.box["token"], lambda self, v: self.box.update(token=v))
    token_time = property(lambda self: self.box["time"], lambda self, v: self.box.update(time=v))

    def authenticate(self):
        # 토큰은 하루 동안 쓸 수 있으므로 다시 발급받지 않고 재사용
        with self.lock:
            if self.token and time.time() - self.token_time < 20 * 3600:
                return True
            return self._issue_token()

    def _issue_token(self):
        url = f"{self.cfg['BASE_URL']}/oauth2/tokenP"
        body = {
            "grant_type": "client_credentials",
            "appkey": self.cfg["APP_KEY"],
            "appsecret": self.cfg["APP_SECRET"],
        }
        try:
            r = requests.post(url, json=body, timeout=10)
            if r.status_code == 200:
                data = r.json()
                self.token = data.get("access_token")
                self.token_time = time.time()
                return bool(self.token)
        except:
            pass
        return False

    def _rank(self, path, tr_id, params):
        """순위 조회 한 번. 한 번에 30종목까지만 옴"""
        headers = {
            "content-type": "application/json; charset=utf-8",
            "authorization": f"Bearer {self.token}",
            "appkey": self.cfg["APP_KEY"],
            "appsecret": self.cfg["APP_SECRET"],
            "tr_id": tr_id,
            "custtype": "P",
        }
        for _ in range(4):
            self.pace()
            try:
                res = requests.get(self.cfg["BASE_URL"] + path, headers=headers, params=params, timeout=10)
                data = res.json()
            except (requests.RequestException, ValueError):
                self.last_error = "한국투자증권 서버에 연결하지 못했어요."
                time.sleep(0.5)
                continue
            if self.busy(data):
                self.last_error = str(data.get("msg1") or "").strip()
                continue
            if data.get("rt_cd") == "0":
                rows = []
                for x in data.get("output") or []:
                    code = x.get("mksc_shrn_iscd") or x.get("stck_shrn_iscd")
                    name = (x.get("hts_kor_isnm") or "").strip()
                    if code and name and not is_fund(name):
                        price, vol = num(x.get("stck_prpr")), num(x.get("acml_vol"))
                        rows.append({"code": code, "name": name, "price": price, "pct": num(x.get("prdy_ctrt")), "vol": vol,
                                     "amount": num(x.get("acml_tr_pbmn")) or price * vol, "exact": bool(x.get("acml_tr_pbmn"))})
                return rows, len(data.get("output") or [])
            self.last_error = str(data.get("msg1") or "조회에 실패했어요.").strip()
            if data.get("msg_cd") in ("EGW00121", "EGW00123"):
                self.token = None
                break
            time.sleep(0.6)  # 호출이 너무 잦을 때 잠시 쉼
        return [], 0

    def by_amount(self, tick=None):
        """거래대금 상위: 코스피, 코스닥을 가격대별로 나눠 많은 종목을 모음"""
        self.last_error = ""
        found, jobs, done = {}, [(m, lo, hi, 0) for m in ("0001", "1001") for lo, hi in BANDS], 0
        while jobs:
            m, lo, hi, depth = jobs.pop(0)
            rows, count = self._rank("/uapi/domestic-stock/v1/quotations/volume-rank", "FHPST01710000", {
                "FID_COND_MRKT_DIV_CODE": "J", "FID_COND_SCR_DIV_CODE": "20171", "FID_INPUT_ISCD": m,
                "FID_DIV_CLS_CODE": "0", "FID_BLNG_CLS_CODE": "3", "FID_TRGT_CLS_CODE": "111111111",
                "FID_TRGT_EXLS_CLS_CODE": "0000001101", "FID_INPUT_PRICE_1": str(lo), "FID_INPUT_PRICE_2": str(hi),
                "FID_VOL_CNT": "", "FID_INPUT_DATE_1": ""})
            for x in rows:
                found[x["code"]] = x
            # 30종목이 모두 100억을 넘으면 그 아래에 더 있을 수 있으므로 가격대를 나눠 다시 조회
            if count >= 30 and rows and min(x["amount"] for x in rows) >= 1e10 and depth < 4 and hi - lo > 10:
                mid = int((max(lo, 1) * hi) ** 0.5)
                jobs += [(m, lo, mid, depth + 1), (m, mid + 1, hi, depth + 1)]
            done += 1
            if tick:
                tick(done / (done + len(jobs)))
        return sorted(found.values(), key=lambda x: -x["amount"])

    def by_gain(self, threshold, tick=None):
        """등락률 상위: 한 가격대가 30종목으로 꽉 차면 더 잘게 나눠 다시 조회"""
        self.last_error = ""
        found, jobs, done = {}, [(m, lo, hi, 0) for m in ("0001", "1001") for lo, hi in BANDS], 0
        while jobs:
            m, lo, hi, depth = jobs.pop(0)
            rows, count = self._rank("/uapi/domestic-stock/v1/ranking/fluctuation", "FHPST01700000", {
                "fid_cond_mrkt_div_code": "J", "fid_cond_scr_div_code": "20170", "fid_input_iscd": m,
                "fid_rank_sort_cls_code": "0", "fid_input_cnt_1": "0", "fid_prc_cls_code": "1",
                "fid_input_price_1": str(lo), "fid_input_price_2": str(hi), "fid_vol_cnt": "",
                "fid_trgt_cls_code": "0", "fid_trgt_exls_cls_code": "0", "fid_div_cls_code": "0",
                "fid_rsfl_rate1": "", "fid_rsfl_rate2": ""})
            for x in rows:
                if x["pct"] >= threshold:
                    found[x["code"]] = x
            if count >= 30 and rows and min(x["pct"] for x in rows) >= threshold and depth < 4 and hi - lo > 10:
                mid = int((max(lo, 1) * hi) ** 0.5)
                jobs += [(m, lo, mid, depth + 1), (m, mid + 1, hi, depth + 1)]
            done += 1
            if tick:
                tick(done / (done + len(jobs)))
        return found

    def _overseas(self, path, tr_id, params):
        headers = {"content-type": "application/json; charset=utf-8", "authorization": f"Bearer {self.token}",
                   "appkey": self.cfg["APP_KEY"], "appsecret": self.cfg["APP_SECRET"], "tr_id": tr_id, "custtype": "P"}
        for _ in range(4):
            self.pace()
            try:
                data = requests.get(self.cfg["BASE_URL"] + path, headers=headers, params=params, timeout=8).json()
            except (requests.RequestException, ValueError):
                time.sleep(0.3)
                continue
            if self.busy(data):
                continue
            if data.get("rt_cd") == "0":
                return data
            if data.get("msg_cd") in ("EGW00121", "EGW00123"):  # 토큰 만료
                self.token = None
                break
            time.sleep(0.5)
        return {}

    def us_rank(self, kind, tick=None):
        """미국 순위(뉴욕, 나스닥, 아멕스). kind는 amount나 gain"""
        self.last_error, found = "", {}
        path, tr_id, more = {"amount": ("trade-pbmn", "HHDFS76320010", {"PRC1": "", "PRC2": ""}), "gain": ("updown-rate", "HHDFS76290000", {"GUBN": "1"})}[kind]
        for i, exch in enumerate(("NAS", "NYS", "AMS")):
            data = self._overseas(f"/uapi/overseas-stock/v1/ranking/{path}", tr_id,
                                  {"EXCD": exch, "NDAY": "0", "VOL_RANG": "3", "AUTH": "", "KEYB": "", **more})
            if not data:
                self.last_error = "미국 순위를 일부 받지 못했어요."
            for x in data.get("output2") or []:
                sym, price = str(x.get("symb") or "").strip().upper(), num(x.get("last"))
                if sym and price > 0:
                    code = f"US:{(x.get('excd') or exch).strip()}:{sym}"
                    found[code] = {"code": code, "name": (x.get("name") or x.get("ename") or sym).strip(), "price": price, "pct": num(x.get("rate")),
                                   "vol": num(x.get("tvol")), "amount": num(x.get("tamt")) or price * num(x.get("tvol")), "exact": True}
            if tick:
                tick((i + 1) / 3)
            time.sleep(0.08)
        return sorted(found.values(), key=lambda x: -x["pct" if kind == "gain" else "amount"])

    def hot_codes(self):
        """한국투자증권 HTS에서 지금 많이 조회하는 20종목: (코드 목록, 못 받은 까닭)"""
        headers = {"content-type": "application/json; charset=utf-8", "authorization": f"Bearer {self.token}", "appkey": self.cfg["APP_KEY"],
                   "appsecret": self.cfg["APP_SECRET"], "tr_id": "HHMCM000100C0", "tr_cont": "", "custtype": "P"}
        why = ""
        def dig(x):  # 답의 모양이 목록이든 하나씩이든 종목코드만 골라냄
            if isinstance(x, list):
                return [c for y in x for c in dig(y)]
            if isinstance(x, dict):
                return [c for k, v in x.items() for c in ([str(v).strip()] if "iscd" in k.lower() and isinstance(v, (str, int)) else dig(v))]
            return []
        for _ in range(3):
            try:
                res = requests.get(self.cfg["BASE_URL"] + "/uapi/domestic-stock/v1/ranking/hts-top-view", headers=headers, timeout=10)
                data = res.json()
            except (requests.RequestException, ValueError) as e:
                why = f"연결 문제 ({type(e).__name__})"
                time.sleep(0.5)
                continue
            codes = [c[-6:] for c in dig({k: v for k, v in data.items() if k.startswith("output")}) if re.fullmatch(r"[A-Z]?[0-9A-Z]{6}", c)]
            if codes:
                return list(dict.fromkeys(codes))[:20], ""
            shape = ", ".join(f"{k} {type(v).__name__} {len(v)}" for k, v in data.items() if isinstance(v, (list, dict)))
            why = " ".join(str(x) for x in (res.status_code, data.get("rt_cd"), data.get("msg_cd"), str(data.get("msg1") or "").strip(), shape) if x not in (None, ""))
            time.sleep(0.6)
        return [], why

    def top_amount(self):
        """지금 거래대금이 많은 20종목 (조회 한 번)"""
        rows, _ = self._rank("/uapi/domestic-stock/v1/quotations/volume-rank", "FHPST01710000", {
            "FID_COND_MRKT_DIV_CODE": "J", "FID_COND_SCR_DIV_CODE": "20171", "FID_INPUT_ISCD": "0000", "FID_DIV_CLS_CODE": "0", "FID_BLNG_CLS_CODE": "3",
            "FID_TRGT_CLS_CODE": "111111111", "FID_TRGT_EXLS_CLS_CODE": "0000001101", "FID_INPUT_PRICE_1": "", "FID_INPUT_PRICE_2": "", "FID_VOL_CNT": "", "FID_INPUT_DATE_1": ""})
        return [(x["code"], x["name"]) for x in rows[:20]]

    def get_us_price(self, code):
        """미국 종목 현재가와 환율. code는 US:NAS:NVDA"""
        _, exch, sym = code.split(":", 2)
        out = self._overseas("/uapi/overseas-price/v1/quotations/price-detail", "HHDFS76200200", {"AUTH": "", "EXCD": exch, "SYMB": sym}).get("output") or {}
        price, base, fx = num(out.get("last")), num(out.get("base")), num(out.get("t_rate"))
        price = price or base  # 장 시작 전에는 비어 있을 수 있음
        if price <= 0:
            return None
        return {"price": price, "diff": price - base if base else 0.0, "pct": (price / base - 1) * 100 if base else 0.0, "fx": fx if 500 < fx < 5000 else 0.0}

    def get_us_daily(self, code):
        """미국 종목 최근 100일: [{date, price}] 오래된 날부터. price는 시가와 종가의 가운데"""
        _, exch, sym = code.split(":", 2)
        rows = self._overseas("/uapi/overseas-price/v1/quotations/dailyprice", "HHDFS76240000",
                              {"AUTH": "", "EXCD": exch, "SYMB": sym, "GUBN": "0", "BYMD": "", "MODP": "0"}).get("output2") or []
        out = {}
        for x in rows:
            close, start = num(x.get("clos")), num(x.get("open"))
            if x.get("xymd") and close > 0:
                out[x["xymd"]] = (close + start) / 2 if start > 0 else close
        return [{"date": d, "price": out[d]} for d in sorted(out)]

    def get_us_chart(self, code, until=None):
        """미국 종목 일봉 최근 100일 (주식 병합·분할 반영). 오래된 날부터"""
        _, exch, sym = code.split(":", 2)
        rows = self._overseas("/uapi/overseas-price/v1/quotations/dailyprice", "HHDFS76240000",
                              {"AUTH": "", "EXCD": exch, "SYMB": sym, "GUBN": "0", "BYMD": until.strftime("%Y%m%d") if until else "", "MODP": "1"})
        if not rows:
            return None  # 받지 못함 (빈 목록은 그때 상장 전)
        rows = rows.get("output2") or []
        out = {}
        for x in rows:
            o, h, l, c = (num(x.get(k)) for k in ("open", "high", "low", "clos"))
            if x.get("xymd") and c > 0:
                o = o or c
                out[x["xymd"]] = {"date": x["xymd"], "open": o, "close": c, "high": max(h, o, c), "low": min(l or c, o, c), "vol": num(x.get("tvol"))}
        return [out[d] for d in sorted(out)]

    def get_minutes(self, code, date, hour):
        """국내 1분봉: date의 hour(HHMMSS)부터 거슬러 최대 120개 {YYMMDDHHMM: (시, 고, 저, 종, 거래량)}. 받지 못하면 None"""
        data = self._overseas("/uapi/domestic-stock/v1/quotations/inquire-time-dailychartprice", "FHKST03010230",
                              {"FID_COND_MRKT_DIV_CODE": "J", "FID_INPUT_ISCD": code, "FID_INPUT_HOUR_1": hour, "FID_INPUT_DATE_1": date,
                               "FID_PW_DATA_INCU_YN": "N", "FID_FAKE_TICK_INCU_YN": ""})
        if not data:
            return None
        rows = data.get("output2") or []
        if not rows and date == dt.now(KST).strftime("%Y%m%d"):  # 오늘 것이 비면 당일 분봉으로 (30개씩)
            rows = (self._overseas("/uapi/domestic-stock/v1/quotations/inquire-time-itemchartprice", "FHKST03010200",
                                   {"FID_ETC_CLS_CODE": "", "FID_COND_MRKT_DIV_CODE": "J", "FID_INPUT_ISCD": code, "FID_INPUT_HOUR_1": hour,
                                    "FID_PW_DATA_INCU_YN": "N"}).get("output2")) or []
        out = {}
        for x in rows:
            o, h, l, c = (num(x.get(k)) for k in ("stck_oprc", "stck_hgpr", "stck_lwpr", "stck_prpr"))
            if x.get("stck_bsop_date") == date and x.get("stck_cntg_hour") and c > 0:
                out[date[2:] + x["stck_cntg_hour"][:4]] = (o or c, h or c, l or c, c, num(x.get("cntg_vol")))
        return out

    def get_us_minutes(self, code, before="", size=3):
        """미국 size분봉 최대 120개 {한국 시각 YYMMDDHHMM: (시, 고, 저, 종, 거래량)}와 다음에 이어 받을 뉴욕 시각. 받지 못하면 None"""
        _, exch, sym = code.split(":", 2)
        data = self._overseas("/uapi/overseas-price/v1/quotations/inquire-time-itemchartprice", "HHDFS76950200",
                              {"AUTH": "", "EXCD": exch, "SYMB": sym, "NMIN": str(size), "PINC": "1", "NEXT": "1" if before else "", "NREC": "120", "FILL": "", "KEYB": before})
        if not data:
            return None
        out, first = {}, ""
        for x in data.get("output2") or []:
            c = num(x.get("last"))
            if x.get("kymd") and x.get("khms") and c > 0:
                out[x["kymd"][2:] + x["khms"].zfill(6)[:4]] = (num(x.get("open")) or c, num(x.get("high")) or c, num(x.get("low")) or c, c, num(x.get("evol")))
                at = x["xymd"] + x["xhms"].zfill(6)
                first = min(first or at, at)
        if first:
            first = (datetime.datetime.strptime(first, "%Y%m%d%H%M%S") - datetime.timedelta(minutes=size)).strftime("%Y%m%d%H%M%S")
        return out, first

    def get_us_dividends(self, sym, start):
        """한국투자증권 권리 조회로 본 배당 {기준일: 주당 달러}. start는 YYYYMMDD"""
        rows = self._overseas("/uapi/overseas-price/v1/quotations/period-rights", "CTRGT011R",
                              {"RGHT_TYPE_CD": "03", "INQR_DVSN_CD": "02", "INQR_STRT_DT": start, "INQR_END_DT": datetime.datetime.now().strftime("%Y%m%d"),
                               "PDNO": sym, "PRDT_TYPE_CD": "", "CTX_AREA_NK50": "", "CTX_AREA_FK50": ""}).get("output") or []
        out = {}
        for x in rows if isinstance(rows, list) else []:
            amount = next((v for v in (num(x.get(k)) for k in ("alct_frcr_unpr", "stkp_dvdn_frcr_amt2", "stkp_dvdn_frcr_amt3", "stkp_dvdn_frcr_amt4")) if v > 0), 0)
            day = str(x.get("acpl_bass_dt") or "")
            if str(x.get("pdno", "")).strip().upper() == sym and amount and len(day) == 8 and x.get("dfnt_yn", "Y") != "N" and x.get("crcy_cd", "USD") in ("USD", ""):
                out[day] = amount
        return out

    def get_fx_daily(self):
        """최근 원/달러 환율 {날짜: 환율}"""
        end = datetime.datetime.now()
        rows = self._overseas("/uapi/overseas-price/v1/quotations/inquire-daily-chartprice", "FHKST03030100",
                              {"FID_COND_MRKT_DIV_CODE": "X", "FID_INPUT_ISCD": "FX@KRW", "FID_INPUT_DATE_1": (end - datetime.timedelta(days=130)).strftime("%Y%m%d"),
                               "FID_INPUT_DATE_2": end.strftime("%Y%m%d"), "FID_PERIOD_DIV_CODE": "D"}).get("output2") or []
        out = {x["stck_bsop_date"]: num(x.get("ovrs_nmix_prpr")) for x in rows if x.get("stck_bsop_date")}
        return {d: v for d, v in out.items() if 500 < v < 5000}

    def pace(self, gap=0.07):
        """여러 화면이 함께 물어봐도 시세 조회 사이를 조금씩 띄움. 너무 잦다는 답을 받으면 10분 동안 더 띄움"""
        if time.time() < self.box.get("slow", 0):
            gap = max(gap, 0.36)
        with self.lock:
            at = max(time.time(), self.box.get("next", 0))
            self.box["next"] = at + gap
        time.sleep(max(0, at - time.time()))

    def busy(self, data):
        """증권사가 1초에 너무 많이 물어봤다고 답했으면 조금 쉼"""
        if data.get("msg_cd") != "EGW00201":
            return False
        self.box["slow"] = time.time() + 600
        time.sleep(0.5)
        return True

    def get_price(self, code):
        """현재가 한 종목. 통합 시세(UN)를 먼저 보고, 안 되면 한국거래소(J) 시세"""
        if code.startswith("US:"):
            return self.get_us_price(code)
        url = f"{self.cfg['BASE_URL']}/uapi/domestic-stock/v1/quotations/inquire-price"
        headers = {
            "content-type": "application/json; charset=utf-8",
            "authorization": f"Bearer {self.token}",
            "appkey": self.cfg["APP_KEY"],
            "appsecret": self.cfg["APP_SECRET"],
            "tr_id": "FHKST01010100",
            "custtype": "P",
        }
        for market in ("UN", "J", "UN", "J"):
            self.pace()
            try:
                r = requests.get(url, headers=headers, timeout=5, params={
                    "FID_COND_MRKT_DIV_CODE": market, "FID_INPUT_ISCD": code})
                data = r.json()
                if self.busy(data):
                    continue
                if data.get("msg_cd") in ("EGW00121", "EGW00123"):  # 토큰 만료
                    self.token = None
                    return None
                out = data.get("output") or {}
                price = float(out.get("stck_prpr") or 0)
                if data.get("rt_cd") == "0" and price > 0:
                    if (out.get("bstp_kor_isnm") or "").strip():
                        sector_box()["names"][code] = out["bstp_kor_isnm"].strip()
                    return {"price": price, "diff": float(out.get("prdy_vrss") or 0),
                            "pct": float(out.get("prdy_ctrt") or 0), "cap": num(out.get("hts_avls")) * 1e8 or num(out.get("lstn_stcn")) * price}
            except (requests.RequestException, ValueError):
                pass
            time.sleep(0.06)
        return None

    def get_flow(self, code):
        """최근 30거래일의 투자자별 순매수, 최근 날부터 [{date, close, frgn, orgn, prsn, vol}] (주). 오늘 것은 장이 끝난 뒤에 나옴. 못 받으면 None"""
        headers = {"content-type": "application/json; charset=utf-8", "authorization": f"Bearer {self.token}", "appkey": self.cfg["APP_KEY"],
                   "appsecret": self.cfg["APP_SECRET"], "tr_id": "FHKST01010900", "custtype": "P"}
        for _ in range(4):
            self.pace()
            try:
                data = requests.get(f"{self.cfg['BASE_URL']}/uapi/domestic-stock/v1/quotations/inquire-investor", headers=headers, timeout=8,
                                    params={"FID_COND_MRKT_DIV_CODE": "J", "FID_INPUT_ISCD": code}).json()
            except (requests.RequestException, ValueError):
                time.sleep(0.3)
                continue
            if self.busy(data):
                continue
            if data.get("rt_cd") == "0":
                rows = []
                for x in data.get("output") or []:
                    who = {k: x.get(f"{k}_ntby_qty") for k in ("frgn", "orgn", "prsn")}
                    if not any(str(v or "").strip() for v in who.values()) or not num(x.get("stck_clpr")):
                        continue  # 아직 집계되지 않은 오늘
                    rows.append({"date": x.get("stck_bsop_date"), "close": num(x["stck_clpr"]), **{k: num(v) for k, v in who.items()},
                                 "vol": sum(num(x.get(f"{k}_shnu_vol")) for k in who)})
                return sorted(rows, key=lambda x: x["date"], reverse=True)
            self.last_error = str(data.get("msg1") or "조회에 실패했어요.").strip()
            if data.get("msg_cd") in ("EGW00121", "EGW00123"):
                self.token = None
                return None
            time.sleep(0.5)
        return None

    def flow_top(self, sell=False):
        """외국인과 기관이 오늘 많이 사거나 판 종목 (장중에는 증권사 직원이 하루 몇 번 모은 어림값). {코드: 종목}"""
        found = {}
        for market in ("0001", "1001"):
            for who in ("0", "1", "2"):  # 전체, 외국인, 기관
                rows, _ = self._rank("/uapi/domestic-stock/v1/quotations/foreign-institution-total", "FHPTJ04400000", {
                    "FID_COND_MRKT_DIV_CODE": "V", "FID_COND_SCR_DIV_CODE": "16449", "FID_INPUT_ISCD": market,
                    "FID_DIV_CLS_CODE": "1", "FID_RANK_SORT_CLS_CODE": "1" if sell else "0", "FID_ETC_CLS_CODE": who})
                found.update({x["code"]: x for x in rows})
        return found

    def news(self, code, name):
        """제목에 회사 이름이 들어간 가장 최근 뉴스 (날짜, 제목). 없거나 못 받으면 None"""
        tight = lambda t: re.sub(r"[^0-9a-z가-힣]", "", t.lower())
        calls = [tight(t) for t in (name, NEWS_NAMES.get(name, "")) if tight(t)]
        self.pace()
        try:
            data = requests.get(self.cfg["BASE_URL"] + "/uapi/domestic-stock/v1/quotations/news-title", timeout=5, headers={
                "content-type": "application/json; charset=utf-8", "authorization": f"Bearer {self.token}", "appkey": self.cfg["APP_KEY"],
                "appsecret": self.cfg["APP_SECRET"], "tr_id": "FHKST01011800", "custtype": "P"}, params={
                "FID_NEWS_OFER_ENTP_CODE": "", "FID_COND_MRKT_CLS_CODE": "", "FID_INPUT_ISCD": code, "FID_TITL_CNTT": "",
                "FID_INPUT_DATE_1": "", "FID_INPUT_HOUR_1": "", "FID_RANK_SORT_CLS_CODE": "", "FID_INPUT_SRNO": ""}).json()
            for x in data.get("output") or []:
                day, title = str(x.get("data_dt") or ""), str(x.get("hts_pbnt_titl_cntt") or "").strip()
                if len(day) == 8 and any(t in tight(title) for t in calls):
                    return day, title
        except (requests.RequestException, ValueError, AttributeError, TypeError):
            pass
        return None

    def get_daily_chart(self, ticker, days=95, until=None):
        try:
            url = f"{self.cfg['BASE_URL']}/uapi/domestic-stock/v1/quotations/inquire-daily-itemchartprice"
            headers = {
                "content-type": "application/json; charset=utf-8",
                "authorization": f"Bearer {self.token}",
                "appkey": self.cfg["APP_KEY"],
                "appsecret": self.cfg["APP_SECRET"],
                "tr_id": "FHKST03010100",
                "custtype": "P",
            }
            last = until or datetime.datetime.now()
            end = last.strftime("%Y%m%d")
            start = (last - datetime.timedelta(days=140)).strftime("%Y%m%d")
            params = {
                "FID_COND_MRKT_DIV_CODE": "J",
                "FID_INPUT_ISCD": ticker,
                "FID_INPUT_DATE_1": start,
                "FID_INPUT_DATE_2": end,
                "FID_PERIOD_DIV_CODE": "D",
                "FID_ORG_ADJ_PRC": "0",
            }
            
            for n in range(5):
                self.pace()
                try:
                    data = requests.get(url, headers=headers, params=params, timeout=10).json()
                except (requests.RequestException, ValueError):
                    time.sleep(0.4)
                    continue
                if self.busy(data):
                    continue
                if data.get("msg_cd") in ("EGW00121", "EGW00123"):  # 토큰 만료
                    self.token = None
                    return None
                if data.get("rt_cd") != "0":
                    time.sleep(0.3)
                    continue
                parsed = []
                for row in data.get("output2") or []:
                    try:
                        parsed.append({
                            "date": row.get("stck_bsop_date"),
                            "open": float(row.get("stck_oprc", 0)),
                            "close": float(row.get("stck_clpr", 0)),
                            "high": float(row.get("stck_hgpr", 0)),
                            "low": float(row.get("stck_lwpr", 0)),
                            "vol": float(row.get("acml_vol", 0)),
                        })
                    except:
                        pass
                return sorted((p for p in parsed if p["close"] > 0), key=lambda x: x["date"])
        except:
            pass
        return None

# ═══════════════════════════════════════════════════════════
#   데이터 분석
# ═══════════════════════════════════════════════════════════
def calc_daily_gain(data):
    if data is None or len(data) < 2:
        return None
    today = data[-1]
    yesterday = data[-2]
    if yesterday["close"] <= 0:
        return None
    gain_pct = ((today["close"] - yesterday["close"]) / yesterday["close"]) * 100
    return {
        "date": today.get("date"),
        "close": today["close"],
        "high": today["high"],
        "low": today["low"],
        "vol": today["vol"],
        "gain_pct": gain_pct,
    }

def check_bb3_macd(data):
    if data is None or len(data) < 30:
        return None
    
    closes = np.array([d["close"] for d in data])
    lows = np.array([d["low"] for d in data])
    n = len(closes)
    
    mid, upper, lower = calc_bollinger(closes, 20, 3)
    macd, sig, hist = calc_macd(closes)
    
    # BB3 하단 터치
    bb3_touch = False
    for i in range(max(0, n-5), n):
        if not np.isnan(lower[i]) and lows[i] <= lower[i] * 1.008:
            bb3_touch = True
            break
    
    # MACD 상태
    macd_state = "대기"
    if n >= 2 and not np.isnan(macd[-1]) and not np.isnan(sig[-1]):
        curr_diff = macd[-1] - sig[-1]
        prev_diff = macd[-2] - sig[-2] if not np.isnan(macd[-2]) else None
        
        if prev_diff is not None and prev_diff < 0 and curr_diff >= 0:
            macd_state = "골든크로스 ✅"
        elif curr_diff < 0 and not np.isnan(hist[-1]) and hist[-1] > hist[-2]:
            macd_state = "Ready"
    
    return {
        "bb3_touch": bb3_touch,
        "macd_state": macd_state,
        "close": closes[-1],
        "gap": (closes[-1] / lower[-1] - 1) * 100 if lower[-1] > 0 else None,
    }

def back_day(data):
    """BB3 하단에 닿은 뒤 처음으로 종가가 5일선 위로 올라온 날이 마지막 봉이나 그 앞 봉이면 알려줌 (70% 매수 자리)"""
    if data is None or len(data) < 30:
        return None
    c, low = (np.array([d[k] for d in data], float) for k in ("close", "low"))
    n, floor = len(c), calc_bollinger(c, 20, 3)[2]
    m5 = pd.Series(c).rolling(5).mean().to_numpy()
    hit = [i for i in range(max(19, n - 21), n) if low[i] <= floor[i] * 1.008]
    if not hit:
        return None
    up = next((i for i in range(hit[-1] + 1, n) if c[i] > m5[i]), None)
    if up is None or up < n - 2 or c[-1] < m5[-1]:
        return None
    day = lambda i: f"{int(str(data[i]['date'])[4:6])}/{int(str(data[i]['date'])[6:8])}"
    return {"touch": day(hit[-1]), "up": day(up), "last": up == n - 1, "ma5": float(m5[-1])}

# ═══════════════════════════════════════════════════════════
#   내 종목 실시간
# ═══════════════════════════════════════════════════════════
KST = ZoneInfo("Asia/Seoul")
MY_PASSWORD = str(st.secrets.get("MY_PASSWORD", ""))
MY_STOCKS = str(st.secrets.get("MY_STOCKS", ""))
HOME_URL = str(st.secrets.get("HOME_URL", "https://claude.ai/artifact/2B7nz4jjvsqkaFUMBbpdyh#home"))

@st.cache_data(ttl=86400, show_spinner="종목코드를 찾는 중...")
def load_codes():
    """한국투자증권이 공개하는 종목코드 파일로 {종목명: 코드} 표를 만듦"""
    codes = {}
    for market, tail in (("kospi", 227), ("kosdaq", 221)):
        r = requests.get(f"https://new.real.download.dws.co.kr/common/master/{market}_code.mst.zip", timeout=20)
        r.raise_for_status()
        with zipfile.ZipFile(io.BytesIO(r.content)) as z:
            text = z.read(z.namelist()[0]).decode("cp949", errors="ignore")
        for line in text.splitlines():
            head = line[:-tail]
            code = head[:9].strip()
            if len(head) > 21 and len(code) == 6:
                codes[head[21:].strip().split("  ")[0]] = code
    return codes

@st.cache_data(ttl=86400, show_spinner=False)
def load_sectors():
    """({코드: 업종}, {코드: [테마들]}). 한국투자증권이 공개하는 파일로 만듦"""
    def lines(name):
        r = requests.get(f"https://new.real.download.dws.co.kr/common/master/{name}.mst.zip", timeout=20)
        r.raise_for_status()
        with zipfile.ZipFile(io.BytesIO(r.content)) as z:
            return z.read(z.namelist()[0]).decode("cp949", errors="ignore").splitlines()
    titles, sectors, themes = {}, {}, {}
    for l in lines("idxcode"):  # 시장 1자리, 업종코드 4자리, 이름
        if l[1:5].isdigit() and l[5:45].strip():
            titles.setdefault(l[1:5], l[5:45].strip())
    for market, tail in (("kospi", 227), ("kosdaq", 221)):
        for l in lines(f"{market}_code"):
            code, info = l[:9].strip(), l[-tail:]
            big, mid = info[3:7], info[7:11]  # 업종 대분류, 중분류
            name = titles.get(mid) if mid.strip("0 ") else None
            name = name or (titles.get(big) if big.strip("0 ") else None)
            if len(code) == 6 and name:
                sectors[code] = name
    try:
        for l in lines("theme_code"):
            m = re.match(r"\d{3}(.+?)\s*([0-9A-Z]{6})\s*$", l)
            if m and m[1].strip() not in themes.setdefault(m[2], []):
                themes[m[2]].append(m[1].strip())
    except Exception:
        pass  # 테마는 없어도 됨
    return sectors, themes

@st.cache_resource
def sector_box():
    """시세를 받을 때 같이 온 업종 이름과, 업종 파일을 마지막으로 못 받은 때"""
    return {"names": {}, "failed": 0.0}

def sector_info(code):
    """(업종, [테마들]). 모르면 빈 글"""
    if ":" in code:
        return "", []
    box, sectors, themes = sector_box(), {}, {}
    if time.time() - box["failed"] > 600:  # 못 받으면 10분 동안은 다시 묻지 않음
        try:
            sectors, themes = load_sectors()
        except Exception:
            box["failed"] = time.time()
    return sectors.get(code) or box["names"].get(code, ""), themes.get(code, [])

def sector_tag(code):
    name = sector_info(code)[0]
    return f"<span style='display:inline-block;font-size:11.5px;font-weight:600;color:#8a6a2c;background:#c9a86626;border-radius:6px;padding:1px 6px;white-space:nowrap;vertical-align:2px'>{html.escape(name)}</span> " if name else ""

def flat(name):
    return str(name).replace(" ", "").upper()

def find_code(name):
    try:
        return {flat(k): v for k, v in load_codes().items()}.get(flat(name), "")
    except Exception:
        return ""

# 증권사와 계좌 이름을 한 가지 모양으로: "키움증권3", "키움 증권 3계좌" -> "키움증권 3"
BROKERS = ["키움증권", "DB증권", "한국투자증권", "미래에셋증권", "삼성증권", "NH투자증권", "KB증권", "신한투자증권", "하나증권",
           "대신증권", "메리츠증권", "토스증권", "카카오페이증권", "유안타증권", "한화투자증권", "교보증권", "신영증권", "LS증권",
           "iM증권", "SK증권", "현대차증권", "유진투자증권", "다올투자증권", "IBK투자증권", "BNK투자증권", "우리투자증권"]
ACCOUNTS = ["일반", "중개형 ISA", "연금저축", "IRP"]

def split_acc(acc):
    """(증권사, 계좌)"""
    text = " ".join(str(acc or "").split())
    m = re.match(r"^(.+?)\s?증권\s*(.*)$", text)
    if m:
        broker, rest = m.group(1).replace(" ", "") + "증권", m.group(2)
    else:
        broker, _, rest = text.partition(" ")
    if broker and broker not in BROKERS:  # "키움", "미래"처럼 줄여 적은 이름
        short = broker.removesuffix("증권").upper()
        broker = next((b for b in BROKERS if short and b.upper().startswith(short)), broker)
    n = re.fullmatch(r"(\d+)\s*번?\s*(계좌)?", rest.strip())
    return broker, n.group(1) if n else rest.strip()

def join_acc(broker, name):
    return " ".join(x for x in split_acc(f"{broker or ''} {name or ''}") if x)

def acc_label(name):
    return f"{name}계좌" if str(name).isdigit() else name or "계좌 미기재"

def read_won(text):
    """'30,000,000' '3000만' '1억 6천만' '300만+200만' -> 원. 빈칸은 0, 못 읽으면 None"""
    if re.search(r".[+-]", str(text or "")):  # 더하기와 빼기
        parts = [(-1 if t[0] == "-" else 1, read_won(t.lstrip("+-"))) for t in re.findall(r"[+-]?[^+-]+", str(text))]
        total = None if any(v is None for _, v in parts) else sum(k * v for k, v in parts)
        return total if total is not None and total >= 0 else None
    t = re.sub(r"[\s,원]", "", str(text or "")).replace("천만", "000만")
    if not t:
        return 0
    m = re.fullmatch(r"(?:(\d+(?:\.\d+)?)억)?(?:(\d+(?:\.\d+)?)만)?(\d+)?", t)
    return round(float(m[1] or 0) * 1e8 + float(m[2] or 0) * 1e4 + int(m[3] or 0)) if m else None

def parse_stocks(text):
    """한 줄에 한 종목: 종목명, 코드(비워도 됨), 수량, 평균매수가, 계좌"""
    rows, bad = [], []
    for line in text.splitlines():
        line = line.strip()
        if not line or line.startswith("#") or line.startswith("MY_STOCKS") or line == '"""':
            continue
        part = [x.strip() for x in line.split(",")]
        try:
            name, code, qty, avg = part[0], part[1], float(part[2]), float(part[3])
            if not name or qty <= 0 or avg <= 0:
                raise ValueError
            rows.append({"name": name, "code": code, "qty": qty, "avg": avg,
                         "acc": join_acc(part[4], "") if len(part) > 4 else ""})
        except (IndexError, ValueError):
            bad.append(line)
    if any(not r["code"] for r in rows):
        for r in rows:
            r["code"] = r["code"] or find_code(r["name"])
    return rows, bad

# 종목 저장: 오빠 GitHub의 비공개 Gist에 암호로 잠가서 보관
GIST_TOKEN = str(st.secrets.get("GIST_TOKEN", "")).strip()
GIST_NAME = "glowing-spoon-my-stocks"

class StoreError(Exception):
    pass

def _box():
    try:
        from cryptography.fernet import Fernet, MultiFernet
    except ImportError:
        raise StoreError("requirements.txt도 GitHub에 올려 주세요.")
    lock = lambda text: Fernet(base64.urlsafe_b64encode(hashlib.scrypt(text.encode(), salt=b"glowing-spoon", n=2 ** 14, r=8, p=1, dklen=32)))
    return MultiFernet([lock(DATA_KEY), lock(APP_SECRET)]) if DATA_KEY else lock(APP_SECRET)

def _github(method, path, **kw):
    try:
        res = requests.request(method, "https://api.github.com" + path, timeout=15, headers={
            "Authorization": f"Bearer {GIST_TOKEN}", "Accept": "application/vnd.github+json"}, **kw)
    except requests.RequestException:
        raise StoreError("GitHub에 연결하지 못했어요. 잠시 뒤 다시 해 주세요.")
    if res.status_code == 401:
        raise StoreError("GIST_TOKEN이 틀렸거나 기한이 지났어요. 새로 만들어 Secrets에 넣어 주세요.")
    if res.status_code in (403, 404):
        raise StoreError("GIST_TOKEN에 gist 권한이 없어요. gist를 체크해서 다시 만들어 주세요.")
    if res.status_code >= 300:
        raise StoreError(f"GitHub 저장소 오류예요 ({res.status_code}). 잠시 뒤 다시 해 주세요.")
    return res.json()

@st.cache_resource
def store_state():
    return {"id": None, "rows": None, "money": {}, "usa": [], "time": 0.0, "lock": threading.Lock()}

def load_rows():
    """저장된 종목. 아직 저장한 적이 없으면 Secrets의 MY_STOCKS"""
    if not GIST_TOKEN:
        return parse_stocks(MY_STOCKS)
    state = store_state()
    with state["lock"]:
        if state["rows"] is None or time.time() - state["time"] > 600:
            for g in _github("GET", "/gists?per_page=100"):
                if g.get("description") == GIST_NAME:
                    files = _github("GET", f"/gists/{g['id']}")["files"]
                    text = files["stocks.txt"]["content"]
                    try:
                        rows = json.loads(_box().decrypt(text.encode()))
                    except Exception:
                        raise StoreError("저장된 종목을 열지 못했어요. APP_SECRET을 바꾸셨다면 Secrets에 DATA_KEY 줄을 만들고 옛날 APP_SECRET 값을 넣어 주세요. 저장된 것은 지워지지 않았어요.")
                    try:
                        money = json.loads(_box().decrypt(files["money.txt"]["content"].encode())) if "money.txt" in files else {}
                    except Exception:
                        raise StoreError("저장된 투자금액을 열지 못했어요. 잠시 뒤 다시 해 주세요.")
                    try:
                        usa = json.loads(_box().decrypt(files["usa.txt"]["content"].encode())) if "usa.txt" in files else []
                    except Exception:
                        usa = None  # 미국주식 화면에서만 알림
                    state.update(id=g["id"], rows=rows, money=money, usa=usa, time=time.time())
                    break
            else:
                state.update(id=None, rows=None, time=0.0)
                return parse_stocks(MY_STOCKS)
        return [{**x, "acc": join_acc(x["acc"], "")} for x in state["rows"]], []

def save_rows(rows, money=None):
    """money를 주면 금액까지 한 번에 저장 (매도처럼 둘이 함께 바뀔 때)"""
    rows = [{k: r[k] for k in ("name", "code", "qty", "avg", "acc")} for r in rows]
    files = {"stocks.txt": {"content": _box().encrypt(json.dumps(rows, ensure_ascii=False).encode()).decode()}}
    state = store_state()
    if money is not None:
        money = {**{k: v for k, v in state["money"].items() if k[0:1] == "@"}, **money}
        files["money.txt"] = {"content": _box().encrypt(json.dumps(money, ensure_ascii=False).encode()).decode()}
    with state["lock"]:
        gid = state["id"] or next((g["id"] for g in _github("GET", "/gists?per_page=100") if g.get("description") == GIST_NAME), None)
        if gid:
            _github("PATCH", f"/gists/{gid}", json={"files": files})
        else:
            gid = _github("POST", "/gists", json={"description": GIST_NAME, "public": False, "files": files})["id"]
        state.update(id=gid, rows=rows, time=time.time(), **({} if money is None else {"money": money}))

def load_money():
    """계좌별 {계좌: [투자금액, 추가 투입금액, 인출한 돈, 예수금 보정]}. load_rows가 함께 받아 둔 것"""
    out = {a: ((v if isinstance(v, list) else [v]) + [0, 0, 0, 0])[:4] for a, v in store_state()["money"].items() if a[0:1] != "@"}
    for v in out.values():
        if not v[0] + v[1] and v[3] > 0:  # 예수금만 적은 계좌: 그때의 총 매입 + 예수금을 투자금액으로
            v[0], v[3] = v[3], 0
    return out

def made_accs(us):
    """만들어 둔 계좌들 (종목이 없어도 목록에 보임)"""
    return list(store_state()["money"].get("@us" if us else "@kr") or [])

def save_made(us, accs):
    save_money(load_money(), {"@us" if us else "@kr": sorted(set(accs))})

def clean_name(broker, name):
    """직접 적은 계좌 이름을 다듬음. 쉼표는 목록을 나누는 글자라 뺌"""
    name = " ".join(re.sub(r"[,\r\n]", " ", str(name or "")).split())
    if broker and name.startswith(broker):
        name = name[len(broker):].strip()
    return split_acc(f"{broker} {name}")[1] if name else ""

def own_acc(items, broker):
    """그 증권사에서 이미 쓰는 계좌. 없으면 일반"""
    return next((a for a in [x["acc"] for x in items] + made_accs(True) if split_acc(a)[0] == broker), join_acc(broker, "일반"))

def rename_acc(old, new):
    """계좌 이름을 바꿈. 국내와 미국 종목, 투자금액, 만든 계좌를 한 번에 저장"""
    if not store_state()["id"]:
        save_rows(load_rows()[0])
    rows, items, state = load_rows()[0], load_us(), store_state()
    same = lambda a: flat(a) == flat(old)
    swap = lambda xs: [{**x, "acc": new} if same(x["acc"]) else x for x in xs]
    with state["lock"]:
        rows, items = swap([{k: x[k] for k in ("name", "code", "qty", "avg", "acc")} for x in rows]), swap(items)
        money = {k if k[0:1] == "@" or not same(k) else new: sorted({new if same(a) else a for a in v}) if k in ("@us", "@kr") else v
                 for k, v in state["money"].items()}
        lock = lambda x: {"content": _box().encrypt(json.dumps(x, ensure_ascii=False).encode()).decode()}
        _github("PATCH", f"/gists/{state['id']}", json={"files": {"stocks.txt": lock(rows), "money.txt": lock(money), "usa.txt": lock(items)}})
        state.update(rows=rows, money=money, usa=items)
    for k in ("undo", "us_undo"):  # 옛 이름으로 되돌아가지 않게
        st.session_state[k] = None
    if same(st.session_state.get("us_acc") or ""):
        st.session_state["us_acc"] = new

def cash_left(rows, money):
    """계좌별 예수금 = 투자금액 + 추가 투입금액 - 인출한 돈 - 총 매입 + 보정. 투자금액을 모르면 None.
    보정: 실제 예수금을 적어 준 때의 차이(판 손익, 배당금, 수수료). 그 뒤로도 계속 저절로 계산됨"""
    out = {}
    for a in {r["acc"] for r in rows} | set(money):
        base, extra, took, fix = money.get(a, [0, 0, 0, 0])
        cost = sum(r["qty"] * r["avg"] for r in rows if r["acc"] == a)
        out[a] = round(base + extra - took - cost + fix) if base + extra or fix else None
    return out

def save_money(money, extra=None):
    if not store_state()["id"]:
        save_rows(load_rows()[0])
    state = store_state()
    money = {**{k: v for k, v in state["money"].items() if k[0:1] == "@"}, **money, **(extra or {})}
    with state["lock"]:
        text = _box().encrypt(json.dumps(money, ensure_ascii=False).encode()).decode()
        _github("PATCH", f"/gists/{state['id']}", json={"files": {"money.txt": {"content": text}}})
        state["money"] = money

def store(rows, message, money=None):
    """저장하고 화면을 새로 그림. 되돌리기용으로 전 상태를 남김"""
    try:
        try:
            before = load_rows()[0]
        except StoreError:
            before = None
        was = dict(store_state()["money"])
        save_rows(rows, money)
    except StoreError as e:
        st.error(str(e))
        return
    st.session_state["undo"], st.session_state["undo_money"] = before, was if money is not None else None
    st.session_state["said"] = message
    st.session_state["my_chart"] = None
    st.session_state["form_no"] = st.session_state.get("form_no", 0) + 1
    st.rerun()

# ═══════════════════════════════════════════════════════════
#   잔고 화면 캡처 읽기
# ═══════════════════════════════════════════════════════════
NOT_NAMES = {"현금", "신용", "종목", "종목명", "주식", "잔고", "주식잔고", "평가", "평가손익", "손익", "손익률", "수익률", "수량", "잔고수량", "보유", "보유수량",
             "매입", "매입가", "매입금액", "평균", "평균가", "평균단가", "평가금액", "현재가", "금액", "합계", "총", "예수금", "보유비중", "비중", "국내", "해외", "전체"}

def ocr_lines(raw, split=False):
    """캡처를 읽어 [(세로 위치, 줄 높이, [낱말])]. split이면 왼쪽 칸과 오른쪽 칸의 줄 높이가 어긋난 화면이라 나눠 읽음"""
    import pytesseract
    from PIL import Image, ImageOps
    img = ImageOps.exif_transpose(Image.open(io.BytesIO(raw))).convert("RGB")
    img.thumbnail((4000, 8000))
    # 배경색과 다를수록 진하게: 어두운 화면이나 빨강, 파랑 글씨도 검은 글씨처럼 읽힘
    small = img.resize((max(img.width // 4, 1), max(img.height // 4, 1)), Image.NEAREST).quantize(16, dither=Image.Dither.NONE)
    back = small.getpalette()[max(small.getcolors())[1] * 3:][:3]
    diff = np.abs(np.asarray(img).astype(np.int16) - np.array(back, dtype=np.int16)).max(axis=2)
    img = Image.fromarray((255 - np.clip(diff * 1.5, 0, 255)).astype(np.uint8))
    scale = 1.0
    if img.height > img.width:
        scale = 1170 / img.width
    elif img.width < 2000:
        scale = min(2000 / img.width, 2.5)
    if img.width * img.height * scale ** 2 > 2.4e7:
        scale = (2.4e7 / (img.width * img.height)) ** 0.5
    img = img.resize((round(img.width * scale), round(img.height * scale)), Image.LANCZOS)
    parts = [img]
    if split:  # 글자가 가장 적게 걸리는 세로줄에서 자름
        ink = (np.asarray(img) < 170).sum(axis=0)
        lo, hi = int(img.width * 0.38), int(img.width * 0.68)
        run = np.convolve(ink, np.ones(25), "same")[lo:hi]
        cut = lo + int(np.flatnonzero(run <= run.min() + 1).mean())
        parts = [img.crop((0, 0, cut, img.height)), img.crop((cut, 0, img.width, img.height))]
    lines = {}
    for k, part in enumerate(parts):
        d = pytesseract.image_to_data(part, lang="kor+eng", config="--psm 6", output_type=pytesseract.Output.DICT, timeout=60)
        for i, word in enumerate(d["text"]):
            if word.strip():
                lines.setdefault((k, d["block_num"][i], d["par_num"][i], d["line_num"][i]), []).append(
                    (d["left"][i], d["top"][i] + d["height"][i] / 2, d["height"][i], word.strip()))
    out = []
    for ws in lines.values():
        ws.sort()
        out.append((sorted(w[1] for w in ws)[len(ws) // 2], sorted(w[2] for w in ws)[len(ws) // 2], [w[3] for w in ws]))
    return sorted(out)

def read_numbers(words):
    """줄에서 숫자를 뽑음: [(값, 종류, 부호가 적혀 있는지)]. 종류는 n(숫자), q(38주), %"""
    out = []
    for w in [" ".join(words)]:
        for m in re.finditer(r"([+\-−–]?)(\d{1,3}(?:[.,]\d{3})+(?:\.\d{1,2})?(?!\d)|\d{1,3}(?:,\d{3})+(?=\d(?:\D|$))|\d+(?:\.\d+)?)(?:\s*(%)|\s?(주)(?![가-힣]))?", w):
            sign, body, unit = m[1], m[2], m[3] or m[4]
            if re.fullmatch(r"\d{1,3}(?:[.,]\d{3})+", body):
                v = float(re.sub(r"[.,]", "", body))
                kind = "q" if unit == "주" else "n"
            else:
                v = float(body.replace(",", ""))
                kind = "%" if unit == "%" or ("." in body and "," not in body) else "q" if unit == "주" else "n"
            out.append((-v if sign in ("-", "−", "–") else v, kind, bool(sign)))
    return out

def jamo(s):
    return unicodedata.normalize("NFD", s)

def match_name(words, names):
    """줄 앞쪽 낱말에서 종목 이름을 찾음: (이름, 확실한지) 또는 None. names는 {붙여 쓴 이름: 이름}"""
    text = []
    for w in words:
        if re.fullmatch(r"[+\-−–]?[\d.,]*\d{3,}[\d.,]*(원|주|%)?|[+\-−–(]?[\d.,]+[%주)]*\)?", w) and not (text and re.fullmatch(r"\d{2,3}", w)):
            if text:
                break
            continue
        w = re.sub(r"[^0-9A-Za-z가-힣&.\-+]", "", w)
        if w and w not in NOT_NAMES:
            text.append(w)
    text = text[:7]
    for size in range(len(text), 0, -1):  # 그대로 있는 이름을 긴 것부터
        for i in range(len(text) - size + 1):
            s = flat("".join(text[i:i + size]))
            if s in names and len(s) > 1:
                return names[s], True
    best = (0, None)
    for size in range(min(len(text), 5), 0, -1):
        for i in range(len(text) - size + 1):
            s = flat("".join(text[i:i + size])).strip(".-+")
            if len(s) < 3 or not re.search(r"[A-Z가-힣]", s):
                continue
            part = [n for n in names if n.startswith(s) and len(s) >= len(n) * 0.45 or n.endswith(s) and len(s) >= len(n) * 0.6] if len(s) >= 4 else []
            if part:  # 뒤가 잘렸거나 앞 글자를 못 읽은 이름
                best = max(best, (0.8 + 0.1 * len(s) / len(min(part, key=len)), names[min(part, key=len)]))
            for n in names:
                if abs(len(n) - len(s)) <= 2 and len(set(n) & set(s)) * 2 >= len(set(s)) - 1:
                    r = difflib.SequenceMatcher(None, jamo(s), jamo(n), autojunk=False).ratio()
                    if r > max(best[0], 0.79):
                        best = (r, names[n])
    return (best[1], False) if best[1] else None

def solve_twice(nums, live=None):
    """보유수량과 매도가능 수량으로 같은 숫자가 두 번 나오고, 매입가, 현재가, 손익, 수익률이 모두 적혀 서로 맞는 화면. 답이 하나일 때만.
    손익과 수익률은 세금과 수수료를 뺀 값이라 계산보다 조금 낮음"""
    ns = [(abs(v), v, signed) for v, kind, signed in nums if kind in "nq" and v]
    plain, pcts, fits = [a for a, _, s in ns if not s], [(v, s) for v, k, s in nums if k == "%"], set()
    for q in {v for v in plain if v == int(v) and plain.count(v) == 2}:
        for p in {v for v in plain if v != q and v >= 50 and (not live or abs(v / live - 1) < 0.12)}:
            for a in {v for v in plain if v not in (q, p) and v >= 50}:
                gain, room, rate = (p - a) * q, q * max(p, a) * 0.006 + 2, (p / a - 1) * 100
                money = any(-room <= (v if s else v * (1 if gain - room / 2 > 0 else -1)) - gain <= 2 + q for g, v, s in ns if g not in (q, p, a))
                pct = any(-0.65 * max(1, p / a) <= (v if s else v * (1 if rate - 0.3 > 0 else -1)) - rate <= 0.02 for v, s in pcts)
                if money and pct:
                    fits.add((int(q), a))
    return (9, *fits.pop(), True) if len(fits) == 1 else None

def solve_holding(nums, live=None):
    """숫자들 가운데 수량과 평균 매수가를 찾음. 수량 x 가격 = 금액이 맞는 짝을 고름: (점수, 수량, 평균가, 확실한지)"""
    fit = solve_twice(nums, live)
    if fit:
        return fit
    ns = [(abs(v), v, signed, kind) for v, kind, signed in nums if kind != "%" and v]
    # "3주"의 주를 숫자 4로 잘못 읽은 경우
    ns += [(float(int(v) // 10), v, False, "4") for v, _, signed, kind in ns[:] if kind == "n" and not signed and v == int(v) and v % 10 == 4 and 10 <= v < 1e5]
    pcts = [(v, signed) for v, kind, signed in nums if kind == "%"]
    near = lambda x, y, tol: abs(x - y) <= max(tol, y * 0.0004)
    found, tagged = {}, any(k == "q" for *_, k in ns)  # "38주"처럼 적힌 수량이 있으면 그것만
    for iq, (q, _, sq, kq) in enumerate(ns):
        if q != int(q) or not 1 <= q <= 1e7 or sq or (tagged and kq != "q"):
            continue
        rest = [(i, *x) for i, x in enumerate(ns) if i != iq]
        avgs = [(a, i, "") for i, a, _, s, k in rest if a >= 50 and not s and k in "n"]
        prices = [(p, i, "") for i, p, _, s, k in rest if p >= 50 and k in "n"]
        prices += [(live, -1, "")] if live else []
        prices += [(v / q, i, "v") for i, v, _, s, k in rest if v / q >= 50 and k == "n" and not s]
        avgs += [(m / q, i, "m") for i, m, _, s, k in rest if m / q >= 50 and k == "n" and not s]
        avgs += [((v - g) / q, ig, "g") for i, v, _, s, _ in rest if not s for ig, _, g0, _, _ in rest if ig != i for g in (g0, -g0) if v > abs(g) and (v - g) / q >= 50]
        for a, ia, da in avgs:
            for p, ip, dp in prices:
                if ia == ip and not da and not dp:
                    continue
                proof = 0  # 평균가가 맞다는 증거: 매입금액, 손익, 수익률
                used, score, gain = {iq, ia if not da else -9, ip if not dp else -9}, 0, (p - a) * q
                hit = lambda want, tol: next((x for x in rest if x[0] not in used and near(x[1], want, tol)), None)
                for skip, want, tol in ((dp == "v", q * p, 1), (da == "m", q * a, q * 0.5 + 1)):
                    x = None if skip else hit(want, tol)
                    if x:
                        score += 2
                        used.add(x[0])  # 숫자 하나를 두 번 쓰지 않음
                        proof += want == q * a and a != p
                g = next((x for x in rest if x[0] not in used and abs(x[1] - abs(gain)) <= max(q * 0.5 + 2, q * p * 0.004)), None) if abs(gain) > q * p * 0.004 else None
                if g and da != "g":
                    score += 2 if g[3] and (g[2] > 0) == (gain > 0) else (1.5 if gain > 0 else 0.5) if not g[3] else -1
                    proof += not g[3] or (g[2] > 0) == (gain > 0)
                rate = (p / a - 1) * 100
                r = next((x for x in pcts if abs(abs(x[0]) - abs(rate)) <= 0.36), None)
                if r and abs(rate) > 0.4:
                    proof += not r[1] or (r[0] > 0) == (rate > 0)
                    score += (1 if rate > 0 else 0.5) if not r[1] else 2 if (r[0] > 0) == (rate > 0) else -2
                score += kq == "q"
                # 지금 가격과 같은 숫자는 수량이 아님
                score -= 4 * bool(live and q >= 50 and abs(q / live - 1) < 0.0005)
                if live:
                    score += 1 if abs(p / live - 1) < 0.03 else -1 if abs(p / live - 1) > 0.35 else 0
                score -= 0.3 * (kq == "4") + 0.3 * bool(da) + 0.1 * bool(dp)
                key = (int(q), round(a))
                if score > found.get(key, (-9,))[0]:
                    found[key] = (score, int(q), round(a, 2) if not da else round(a), proof)
    if not found:
        return None
    top = sorted(found.values(), reverse=True)
    # 반올림 차이뿐인 답은 같은 답으로 봄
    rival = next((x[0] for x in top[1:] if x[1] != top[0][1] or abs(x[2] / top[0][2] - 1) > 0.001), -9)
    return (*top[0][:3], top[0][3] > 0 and top[0][0] >= 3 and top[0][0] - rival >= 0.6)

def solve_closed(nums, live=None):
    """장이 닫혀 평가금액과 현재가가 빈칸인 잔고: 보유수량과 가능수량으로 같은 숫자가 두 번, 나머지 하나가 매입단가. 아니면 None"""
    ns = [abs(v) for v, kind, signed in nums if kind in "nq" and v and not signed]
    twice = {v for v in ns if ns.count(v) == 2 and v == int(v) and v <= 1e7}
    rest = [v for v in ns if v not in twice]
    if len(twice) != 1 or len(rest) != 1 or rest[0] < 50:
        return None
    far = abs(rest[0] / live - 1) if live else 9
    # 지금 가격과 똑같으면 매입단가가 아니라 현재가일 수도 있어서 확인을 부탁함
    return 3, int(twice.pop()), rest[0], 0.0005 < far < 0.5

def read_holdings(lines, codes, price=lambda codes: {}):
    """캡처 줄들에서 [{name, code, qty, avg, sure}]"""
    names = {flat(n): n for n in codes}
    marks = []
    for i, (y, h, words) in enumerate(lines):
        got = match_name(words, names)
        if got:
            marks.append((i, y, h, *got))
    # 이름이 숫자 줄과 나란할 때와, 숫자 두 줄의 가운데 있을 때를 모두 해 보고 잘 맞는 쪽을 씀
    best, live = (-1, []), price(sorted({codes[m[3]] for m in marks}))
    gaps = sorted(b[1] - a[1] for a, b in zip(marks, marks[1:]))
    pitch = gaps[len(gaps) // 2] if gaps else (marks[0][2] * 5 if marks else 0)
    for shift in (0, pitch / 2):
        rows, total = [], 0
        for k, (i, y, h, name, exact) in enumerate(marks):
            end = marks[k + 1][1] if k + 1 < len(marks) else y + max(pitch, h * 9)
            nums = []
            for j, (yy, hh, words) in enumerate(lines):
                if y - shift - h * 0.6 <= yy < end - shift - h * 0.6:
                    if j == i:  # 이름 속 숫자(KODEX 200)는 뺌
                        words = words[:]
                        for d in re.findall(r"\d+", name):
                            if d in words[:4]:
                                words.remove(d)
                    nums += read_numbers(words)
            code = codes[name]
            s = solve_holding(nums, live.get(code))
            if exact and (not s or s[0] < 2.5):
                s = solve_closed(nums, live.get(code)) or s
            if s and (exact or s[0] >= 2.5):
                total += s[0] * (1 if s[3] else 0.5)
                rows.append({"name": name, "code": code, "qty": s[1] if s[0] >= 2.5 else 0, "avg": s[2] if s[0] >= 2.5 else 0,
                             "sure": s[3] and (exact or s[0] >= 4)})
            elif exact and nums:
                rows.append({"name": name, "code": code, "qty": 0, "avg": 0, "sure": False})
        if total > best[0]:
            best = (total, rows)
    # 화면의 총 매입금액과 읽은 것을 모두 더한 값이 같으면 전부 맞게 읽은 것
    every, total = [abs(v) for *_, words in lines for v, k, _ in read_numbers(words) if k == "n"], sum(r["qty"] * r["avg"] for r in best[1])
    if len(best[1]) > 1 and all(r["qty"] for r in best[1]) and any(abs(v / total - 1) < 0.00002 for v in every):
        for r in best[1]:
            r["sure"] = True
    out = {}
    for r in best[1]:  # 같은 종목이 두 번 잡히면 확실한 것만
        old = out.get(r["code"])
        if not old or r["sure"] > old["sure"] or (not old["qty"] and r["qty"]):
            out[r["code"]] = r
    return list(out.values())

def us_numbers(words):
    """미국주식 줄의 숫자: [(값, 부호 1/-1/0, 종류, 적힌 글자)]. 종류는 $, q(주), %, n"""
    out = []
    for m in re.finditer(r"([+\-−–]?)\s?(\$?)([+\-−–]?)(\d{1,3}(?:,\d{3})+|\d+)(\.\d+)?\s?(%|주(?![가-힣]))?", " ".join(words)):
        s, dollar, s2, whole, dec, unit = m.groups()
        sign = s or s2
        text = whole.replace(",", "") + (dec or "")
        out.append((float(text), -1 if sign and sign != "+" else 1 if sign else 0, "%" if unit == "%" else "q" if unit else "$" if dollar else "n", text))
    return out

def solve_us(nums, price, fx):
    """(수량, 평균가 달러, 확실한지). 평가금 / 지금 시세로 수량을 고르고, 손익이나 수익률로 평균가를 구함"""
    if not price:
        q = next((v for v, _, k, _ in nums if k == "q"), 0)
        return q, 0, False
    qtys = []
    for i, (v, sign, kind, text) in enumerate(nums):
        if sign or kind == "$":
            continue
        qtys.append((v, i, kind == "q"))
        if kind != "q":  # "3주"의 주를 숫자나 %로 잘못 읽은 경우
            qtys += [(float(text[:-n]), i, False) for n in (1, 2) if len(text) > n and not text[:-n].endswith(".")]
    pcts = [(v, sign, i) for i, (v, sign, kind, text) in enumerate(nums) if kind == "%"]
    best = (0, 0, 0, False)
    for iv, (v, sign, kind, _) in enumerate(nums):
        if sign or kind in "%q" or not v:
            continue
        for rate in ([1] if kind == "$" else [1, fx] if fx else [1]):
            value = v / rate
            for q, iq, tagged in qtys:
                if iq == iv or not q or q > 1e7:
                    continue
                off = abs(value / (q * price) - 1)
                if off > 0.045 + (0.005 / value if rate == 1 else 0.5 / v):
                    continue
                score, avg = 2 + tagged - off * 5, 0
                for ip, (g, gs, gk, _) in enumerate(nums):  # 손익
                    if not gs or gk == "%" or ip in (iv, iq):
                        continue
                    cost = value - gs * g / rate
                    if cost <= 0:
                        continue
                    pct = (value / cost - 1) * 100
                    if any(abs(abs(p) - abs(pct)) <= 0.15 + (100 * 0.01 / cost if rate == 1 else 100 / (cost * rate)) for p, _, _ in pcts):
                        # 금액이 아주 작으면 반올림 때문에 수익률로 구하는 편이 정확
                        p = min((p for p, _, _ in pcts), key=lambda p: abs(abs(p) - abs(pct)))
                        a = cost / q if value > 5 else price / (1 + gs * p / 100)
                        if score + 3 > best[0]:
                            best = (score + 3, q, a, True)
                for ia, (a, sa, ka, _) in enumerate(nums):  # 평균가가 그대로 적힌 화면
                    if sa or ka in "%q" or ia in (iv, iq) or not a:
                        continue
                    a = a / rate
                    pct = (price / a - 1) * 100
                    near = any(abs(abs(p) - abs(pct)) <= 1.5 and (not s or (s > 0) == (pct > 0)) for p, s, _ in pcts) and 0.02 < a / price < 50
                    total = any(im not in (iv, iq, ia) and not sm and abs(m / rate / (a * q) - 1) < 0.002 for im, (m, sm, _, _) in enumerate(nums))
                    if (near or total) and score + 2 + near + total > best[0]:
                        best = (score + 2 + near + total, q, a, True)
                if score > best[0]:
                    best = (score, q, 0, False)
    return best[1], best[2], best[3]

def us_part(lines, force):
    """줄을 (국내, 미국)으로 나눔. '해외주식' 제목이 있으면 그 아래가 미국, 달러 금액이 많으면 모두 미국"""
    kr, us, now = [], [], None
    for line in lines:
        head = flat("".join(line[2]))
        now = "us" if "해외주식" in head else "kr" if "국내주식" in head else now
        (us if now == "us" else kr).append(line)
    if us:
        return kr, us
    return ([], lines) if force or sum("$" in w for *_, ws in lines for w in ws) >= 2 else (lines, [])

def read_us(lines, codes, price):
    """미국주식 캡처 줄들에서 [{sym, exch, name, qty, avg, sure}]"""
    names = {}
    for sym, (_, name) in codes.items():
        names.setdefault(flat(name), sym)
    for name, sym in US_FAMOUS.items():
        if sym in codes:
            names[flat(re.sub(r"\s*\([A-Z]+\)$", "", name))] = sym
    nice = {v: re.sub(r"\s*\([A-Z]+\)$", "", k) for k, v in US_FAMOUS.items()}
    marks = []
    for i, (y, h, words) in enumerate(lines):
        if not any(k != "%" and v for v, _, k, _ in us_numbers(words)) and not any(re.fullmatch(r"[A-Z]{2,5}", w) for w in words):
            continue
        # 티커의 O를 숫자 0으로 읽은 경우 (V00 -> VOO)
        words = [w.replace("0", "O") if re.fullmatch(r"[A-Z][A-Z0]{1,4}", w) and w not in codes and w.replace("0", "O") in codes else w for w in words]
        text = [w for w in words if not re.match(r"[$+\-−–(]?[$+\-−–]?\d", w)]
        sym = next((s for s in (re.sub(r"[^A-Z./]", "", w).strip(".").replace(".", "/") for w in text if re.fullmatch(r"\W*[A-Z./]{2,6}\W*", w)) if len(s) > 1 and s in codes), None)
        got = (sym, True) if sym else match_name([w for w in text if re.search(r"[A-Za-z가-힣]{2,}|[가-힣]", w)], names)
        if got:
            marks.append((i, y, h, *got))
    live = price(sorted({f"US:{codes[m[3]][0]}:{m[3]}" for m in marks}))
    fx = next((p["fx"] for p in live.values() if p.get("fx")), 0)
    gaps = sorted(b[1] - a[1] for a, b in zip(marks, marks[1:]))
    pitch = gaps[len(gaps) // 2] if gaps else 0
    out = {}
    for k, (i, y, h, sym, exact) in enumerate(marks):
        end = min(marks[k + 1][1] if k + 1 < len(marks) else 1e9, y + max(pitch * 1.3, h * 7))
        nums = [n for yy, _, words in lines if y - h * 0.6 <= yy < end - h * 0.6 for n in us_numbers(words)]
        p = live.get(f"US:{codes[sym][0]}:{sym}") or {}
        qty, avg, sure = solve_us(nums, p.get("price"), fx)
        if not qty and not (exact and any(k == "$" for _, _, k, _ in nums)):
            continue
        row = {"sym": sym, "exch": codes[sym][0], "name": nice.get(sym) or codes[sym][1], "qty": qty, "avg": round(avg, 4), "sure": sure and exact}
        if sym not in out or (sure and not out[sym]["sure"]):
            out[sym] = row
    return list(out.values())

def us_names(codes):
    """{붙여 쓴 이름: 종목 기호}. 자주 쓰는 한글 이름이 먼저"""
    names = {flat(name): sym for sym, (_, name) in codes.items()}
    for name, sym in US_FAMOUS.items():
        if sym in codes:
            for form in (r"\s*\([A-Z]+\)$", r"\s*\(.*\)$"):
                names[flat(re.sub(form, "", name))] = sym
    return names

def is_orders(lines):
    """잔고가 아니라 주문내역 화면인지"""
    text = ["".join(w) for *_, w in lines]
    return sum("구매완료" in t or "판매완료" in t for t in text) >= 1 and not any("평균" in t for t in text)

def read_orders(lines, codes):
    """주문내역의 '주식 모으기'에서 하루에 모으는 금액: {종목 기호: 원}. 같은 날 같은 종목을 두 번 모으면 더함"""
    names, out, sym, last, day, first = us_names(codes), {}, None, None, 0, {}
    for *_, words in lines:
        text = "".join(words)
        if re.match(r"20\d\d년", text):
            day += 1
        elif "모으기" in text:
            if last and first.setdefault(last[0], day) == day:  # 여러 날이 보이면 맨 위(최근) 날만
                out[last[0]] = out.get(last[0], 0) + last[1]
            last = None
        elif "구매완료" in text:
            m = re.search(r"\((\d[\d,]*)", text)
            won = m[1] if m else ""
            if re.search(r",\d{4,}$", won):  # 뒤의 '원'을 숫자로 잘못 읽음
                won = re.sub(r"(,\d{3})\d+$", r"\1", won)
            elif "," not in won and len(won) > 4 and won[-4] == "1":  # 쉼표를 1로 잘못 읽음
                won = won[:-4] + won[-3:]
            won = float(won.replace(",", "") or 0)
            last = (sym, won) if sym and 1000 <= won <= 1e7 else None
            sym = None
        elif not re.search(r"\d", text):
            text = [re.sub(r"[^A-Za-z가-힣&]", "", t) for t in words]
            one = "".join(text)
            got = one if one in codes and len(one) > 1 else (match_name([t for t in text if t], names) or (None,))[0]
            sym = got or sym
    return out

def read_cards(lines, codes, price):
    """토스나 카카오페이처럼 종목마다 '내 평균 ○○원'이 적힌 화면: ([{sym, exch, name, qty, avg, sure}], 이름을 못 읽은 수).
    종목 하나는 앞 '내 평균' 다음부터 이번 '내 평균'까지. 평가금액 - 손익 = 수량 x 평균이 맞는지로 확인"""
    names = us_names(codes)
    nice, blocks, block = {v: re.sub(r"\s*\([A-Z]+\)$", "", k) for k, v in US_FAMOUS.items()}, [], []
    for i, (y, h, words) in enumerate(lines):
        nums = us_numbers(words)
        gain = next(((v, s) for v, s, k, _ in nums if k == "%"), None)
        if gain and not any(k != "%" for *_, k, _ in nums):
            gain = None
        block.append((words, nums, gain))
        # 평균 줄: 바로 앞 몇 줄 안에 수익률이 있고, 글자 뒤에 금액 하나만 있음
        if not gain and any(g for *_, g in block[-4:-1]) and any("평균" in w or w == "내" for w in words) and any(v >= 1 for v, *_ in nums):
            blocks.append(block)
            block = []
    found, missed = [], 0
    for block in blocks:
        words, nums, _ = block[-1]
        dollar = any(k == "$" for *_, k, _ in nums)
        avg = next(v for v, *_ in nums if v >= 1)
        at = max(i for i, (*_, g) in enumerate(block) if g)
        pct, sign = block[at][2]
        gain = next(v for v, _, k, _ in block[at][1] if k != "%")
        rest = [(w, n) for i, (w, n, _) in enumerate(block[:-1]) if i != at]
        # 이름은 숫자가 없는 줄, 아래에서 가까운 것부터
        sym = None
        for w, _ in reversed(rest):
            text = [re.sub(r"[^A-Za-z가-힣&]", "", t) for t in w if not re.search(r"\d", t)]
            one = "".join(text)
            sym = one if one in codes and len(one) > 1 else (match_name([t for t in text if t], names) or (None,))[0]
            if sym:
                break
        found.append((sym, avg, dollar, pct, sign, gain, [x for _, n in rest for x in n]))
        missed += not sym
    live = price(sorted({f"US:{codes[f[0]][0]}:{f[0]}" for f in found if f[0]}))
    fx, out = next((p["fx"] for p in live.values() if p.get("fx")), 0), []
    for sym, avg, dollar, pct, sign, gain, nums in found:
        p = live.get(f"US:{codes[sym][0]}:{sym}") if sym else None
        if not p or not (dollar or fx):
            continue
        rate, best = 1 if dollar else fx, None
        for value, _, kind, text in nums:
            cost = value - (sign or 1) * gain
            if kind in "q%" or cost <= 0 or abs(abs(value / cost - 1) * 100 - pct) > 0.06 + 100 / cost:
                continue  # 평가금액, 손익, 수익률이 서로 맞아야 함
            for q0, _, k, t in nums:
                if t == text:
                    continue
                for cutoff in (0,) if k == "q" else (0, 1, 2):  # '주'를 숫자로 잘못 읽은 경우
                    short = t[:len(t) - cutoff]
                    if not short or short.endswith(".") or not float(short):
                        continue
                    q = float(short)
                    room = 0.6 * 10 ** -(len(short.split(".")[1]) if "." in short else 9) / q + 0.0005  # 화면에서 줄여 적은 만큼
                    off, near = abs(cost / (q * avg) - 1), abs(value / (q * p["price"] * rate) - 1) < 0.06 + room
                    if near and (best is None or (off > room, off) < best[0]):
                        best = ((off > room, off), q, avg if off <= room else cost / q, off <= room)
        if best:
            out.append({"sym": sym, "exch": codes[sym][0], "name": nice.get(sym) or codes[sym][1], "qty": best[1], "avg": round(best[2] / rate, 4), "sure": best[3]})
        else:
            missed += 1
    return out, missed

@st.cache_data(ttl=600, max_entries=10, show_spinner="캡처를 읽는 중이에요. 몇 초 걸려요...")
def read_any(raw, force_us):
    """캡처 한 장 읽기: (국내 종목들, 미국 종목들, 못 읽은 수, 주문내역이면 {종목: 매일 모으는 원}). 캡처는 저장하지 않고 읽은 결과만 잠깐 기억"""
    lines = ocr_lines(raw)
    if is_orders(lines):
        return [], [], 0, read_orders(ocr_lines(raw, True), load_us_codes())
    kr, us = us_part(lines, force_us)
    def price(codes):
        client, box = get_kis_client(), {"data": {}}
        if codes and client.authenticate():
            fetch_prices(client, codes, box)
        return {c: v[0] for c, v in box["data"].items()}
    if sum("평균" in "".join(w) for *_, w in lines) >= 1:
        cards, missed = read_cards(ocr_lines(raw, True), load_us_codes(), price)
        if cards:
            return [], cards, missed, None
    return (read_holdings(kr, load_codes(), lambda codes: {c: v["price"] for c, v in price(codes).items()}) if kr else [],
            read_us(us, load_us_codes(), price) if us else [], 0, None)

def us_shot_form(found, no, rows, daily={}):
    """캡처에서 찾은 미국주식을 확인하고 등록. daily: 주문내역에서 읽은 매일 모으는 금액(원)"""
    unsure = sum(not x["sure"] for x in found.values())
    st.markdown(f"**🌎 미국주식 {len(found)}종목을 찾았어요.** " + (f"⚠️ 표시 {unsure}종목은 숫자를 꼭 확인해 주세요." if unsure else "숫자가 맞는지 한 번만 봐 주세요."))
    try:
        items = load_us()
    except StoreError as e:
        st.error(str(e))
        return
    with st.form(f"us_shot_{no}_{'_'.join(found)}", border=False):
        broker, account = pick_acc(items + rows, st.session_state.get("us_acc", ""))
        unit = st.selectbox("매일 모으기 단위", list(US_UNITS), key=f"uu_{no}_{bool(daily)}")
        if daily:
            st.caption(f"주문내역에서 매일 모으는 금액을 {sum(x in daily for x in found)}종목 찾아 미리 적었어요.")
        picked = []
        for sym, x in found.items():
            use = st.checkbox(f"**{x['name']}** {sym}" + ("" if x["sure"] else " ⚠️ 확인해 주세요"), value=True, key=f"uuse_{no}_{sym}")
            c1, c2, c3 = st.columns(3)
            qty = c1.number_input("수량 (주)", min_value=0.0, value=float(x["qty"]) or None, step=0.000001, format="%.6f", key=f"uq_{no}_{sym}")
            avg = c2.number_input("평균 매수가 (달러)", min_value=0.0, value=float(x["avg"]) or None, step=0.01, format="%.4f", key=f"ua_{no}_{sym}")
            amount = c3.number_input("매일 모으는 금액 (안 모으면 비우기)", min_value=0.0, value=daily.get(sym), step=1.0, format="%g", key=f"um_{no}_{sym}_{daily.get(sym, 0):.0f}")
            picked.append((use, x, qty or 0, avg or 0, amount))
        go = st.form_submit_button("미국주식에 한 번에 등록하기", type="primary", use_container_width=True)
    st.caption("같은 계좌에 이미 있는 종목은 캡처의 수량과 평균 매수가로 바꿔요. 모으는 금액을 비워 두면 전에 적은 모으기는 그대로 둬요.")
    if not go:
        return
    acc, picked = join_acc(broker, account), [p for p in picked if p[0]]
    empty = [x["name"] for _, x, qty, avg, _ in picked if not qty or not avg]
    if not broker:
        st.error("증권사를 골라 주세요.")
    elif not picked:
        st.error("등록할 종목을 하나 이상 골라 주세요.")
    elif empty:
        st.error("수량과 평균 매수가를 적어 주세요: " + ", ".join(empty))
    else:
        items = [dict(x) for x in items]
        for _, x, qty, avg, amount in picked:
            old = next((y for y in items if y["sym"] == x["sym"] and flat(y["acc"]) == flat(acc)), None)
            if not old:
                old = {"sym": x["sym"], "exch": x["exch"], "name": x["name"], "acc": acc, "amount": 0.0, "kind": US_UNITS[unit], "on": False}
                items.append(old)
            old.update(qty=float(qty), cost=float(qty) * float(avg), since=us_day(True))
            if amount:
                old.update(amount=float(amount), kind=US_UNITS[unit], on=True)
        st.session_state.update(us_acc=acc, form_no=st.session_state.get("form_no", 0) + 1)
        message = f"미국주식 {len(picked)}종목을 {acc}에 등록했어요. 위의 미국 메뉴에서 볼 수 있어요."
        if not store_us(items, message, True):
            st.session_state["form_no"] -= 1

def add_by_shot(rows, no, only_us=False):
    st.caption("증권사 앱의 **잔고** 화면을 캡처해서 올려요. 국내와 미국 주식을 저절로 나눠요. 수량, 평가금액, 손익이 같이 보이면 가장 정확해요. 주식 모으기를 하시면 **주문내역** 화면도 같이 올려 주세요. 매일 모으는 금액을 저절로 적어 드려요. 캡처는 저장하지 않아요.")
    shots = st.file_uploader("잔고 화면 캡처 (여러 장 가능)", type=["png", "jpg", "jpeg", "webp"], accept_multiple_files=True, key=f"shot_{only_us}_{no}")
    if not shots:
        return
    found, usa, daily, orders = {}, {}, {}, 0
    for shot in shots:
        try:
            got, abroad, missed, saving = read_any(shot.getvalue(), only_us)
            if saving is not None:
                orders += 1
                for sym, won in saving.items():  # 여러 장에 겹친 주문은 한 번만
                    daily[sym] = max(won, daily.get(sym, 0))
            if missed:
                st.warning(f"{shot.name}에서 {missed}종목은 가려졌거나 글자가 흐려서 읽지 못했어요. 빠진 종목은 직접 추가해 주세요.")
        except Exception as e:
            missing = isinstance(e, ImportError) or type(e).__name__ in ("TesseractNotFoundError", "TesseractError")
            st.error("글자 읽는 도구가 아직 설치되지 않았어요. 몇 분 뒤에 다시 해 주세요. 계속되면 앱을 한 번 재부팅해 주세요." if missing
                     else f"{shot.name}을(를) 읽지 못했어요. 다시 캡처해서 올려 주세요.")
            continue
        for x in got:  # 여러 장에 겹친 종목은 확실한 쪽
            if x["code"] not in found or x["sure"] > found[x["code"]]["sure"]:
                found[x["code"]] = x
        for x in abroad:
            if x["sym"] not in usa or (x["sure"] and not usa[x["sym"]]["sure"]):
                usa[x["sym"]] = x
    if usa:
        us_shot_form(usa, f"{only_us}_{no}", rows, daily)
        if not found:
            return
        st.divider()
        st.markdown("**🇰🇷 국내주식**")
    if not found and orders:
        st.warning("주문내역 화면만 있어요. 수량과 평균이 보이는 **잔고 화면도 같이** 올려 주세요. 주문내역에서는 매일 모으는 금액만 읽어요.")
        return
    if not found:
        st.warning("종목을 찾지 못했어요. 종목 이름과 수량이 보이는 잔고 화면인지 확인해 주세요.")
        return
    unsure = sum(not x["sure"] for x in found.values())
    st.markdown(f"**{len(found)}종목을 찾았어요.** " + (f"⚠️ 표시 {unsure}종목은 숫자를 꼭 확인해 주세요." if unsure else "숫자가 맞는지 한 번만 봐 주세요."))
    with st.form(f"shot_form_{no}_{'_'.join(found)}", border=False):
        broker, account = pick_acc(rows)
        picked = []
        for code, x in found.items():
            use = st.checkbox(f"**{x['name']}**" + ("" if x["sure"] else " ⚠️ 확인해 주세요"), value=True, key=f"use_{no}_{code}")
            c1, c2 = st.columns(2)
            qty = c1.number_input("수량 (주)", min_value=0, value=int(x["qty"]) or None, step=1, key=f"sq_{no}_{code}")
            avg = c2.number_input("평균 매수가 (원)", min_value=0.0, value=float(x["avg"]) or None, step=1.0, format="%.0f", key=f"sa_{no}_{code}")
            if x["qty"] and x["avg"]:
                st.caption(("⚠️ " if not x["sure"] else "") + f"산 금액 약 {x['qty'] * x['avg']:,.0f}원")
            picked.append((use, {"name": x["name"], "code": code, "qty": float(qty or 0), "avg": float(avg or 0)}))
        clean = st.checkbox("이 계좌에서 캡처에 없는 종목은 지우기 (다 판 종목 정리)", value=False, key=f"clean_{no}")
        go = st.form_submit_button("한 번에 등록하기", type="primary", use_container_width=True)
    st.caption("같은 계좌에 이미 있는 종목은 더하지 않고 캡처의 수량과 평균 매수가로 바꿔요.")
    if go:
        acc, new = join_acc(broker, account), [x for use, x in picked if use]
        empty = [x["name"] for x in new if not x["qty"] or not x["avg"]]
        if not broker:
            st.error("증권사를 골라 주세요.")
        elif not new:
            st.error("등록할 종목을 하나 이상 골라 주세요.")
        elif empty:
            st.error("수량과 평균 매수가를 적어 주세요: " + ", ".join(empty))
        else:
            fresh, same = {x["code"]: {**x, "acc": acc} for x in new}, lambda r: flat(r["acc"]) == flat(acc)
            keep = [fresh.pop(r["code"]) if same(r) and r["code"] in fresh else r for r in rows
                    if not (clean and same(r) and r["code"] not in found)]
            gone = [r["name"] for r in rows if clean and same(r) and r["code"] not in found]
            store(keep + list(fresh.values()), f"{acc}에 {len(new)}종목을 등록했어요." + (f" 지운 종목: {', '.join(gone)}" if gone else ""))

@st.dialog("캡처로 한 번에 등록", width="large")
def shot_dialog():
    try:
        add_by_shot(load_rows()[0], st.session_state.get("form_no", 0))
    except StoreError as e:
        st.error(str(e))

@st.fragment
def shot_button():
    if st.button("캡처로 한 번에 등록", key="shot_open"):
        shot_dialog()

@st.fragment
def edit_stocks():
    said = st.session_state.pop("said", None)
    if said:
        st.toast(said, icon="✅")
    slot = st.container()
    if said:
        slot.success(said)
    with st.expander("증권사 추가"):
        if not GIST_TOKEN:
            st.markdown("**처음 한 번만** 저장 공간을 연결하면, 다음부터는 여기서 바로 추가할 수 있어요.\n\n"
                        "1. 아래 버튼을 눌러 GitHub 열쇠를 만들어요. **Expiration**은 No expiration, 체크는 **gist** 하나면 돼요.\n"
                        "2. 맨 아래 초록 버튼 **Generate token**을 누르고 `ghp_`로 시작하는 글자를 복사해요.\n"
                        "3. Streamlit의 Secrets에 이 줄을 추가하고 저장해요.")
            st.link_button("GitHub 열쇠 만들기", "https://github.com/settings/tokens/new?scopes=gist&description=my-stocks")
            st.code('GIST_TOKEN = "ghp_로 시작하는 글자"', language="toml")
            return
        try:
            rows, broken = load_rows()[0], False
        except StoreError as e:
            st.error(str(e))
            rows, broken = [], True
        if broken:
            return
        broker_form(False, rows)
        if st.session_state.get("undo") is not None and st.button("방금 바꾼 것 되돌리기", key="undo_go"):
            store(st.session_state["undo"], "되돌렸어요.", st.session_state.get("undo_money"))

def broker_form(us, rows):
    """증권사만 고르면 계좌가 생기고 바로 그 계좌 창이 열림"""
    broker = st.selectbox("증권사", BROKERS, index=None, placeholder="증권사를 골라요", key=f"new_broker_{us}_{st.session_state.get('desk_no', 0)}")
    c1, c2 = st.columns([3, 1], vertical_alignment="bottom")
    name = clean_name(broker, c1.text_input("계좌 이름 (마음대로, 안 적어도 돼요)", placeholder="예: 단타용, 배당 모으기", max_chars=15, key=f"new_name_{us}_{st.session_state.get('desk_no', 0)}"))
    if c2.button("만들기", key=f"new_broker_go_{us}", type="primary", use_container_width=True):
        if not broker:
            st.error("증권사를 골라 주세요.")
            return
        have = [x["acc"] for x in rows] + made_accs(us)
        acc = next((a for a in have if split_acc(a)[0] == broker and (not name or flat(a) == flat(join_acc(broker, name)))), None)
        if not acc:
            acc = join_acc(broker, name or "일반")
            try:
                save_made(us, made_accs(us) + [acc])
            except StoreError as e:
                st.error(str(e))
                return
        open_desk(us, acc)
    st.caption("만든 뒤에는 아래 목록에서 **증권사 이름을 누르면** 종목을 추가하고 고칠 수 있어요. 캡처로 넣으실 때는 여기서 만들지 말고 오른쪽 위의 **캡처로 한 번에 등록**을 누르세요.")

def open_desk(us, acc, tab=None):
    """계좌 창을 엶. 화면이 저절로 새로 고쳐져도 닫히지 않게 맨 바깥에서 그림"""
    st.session_state.update(desk={"us": us, "acc": acc, "tab": tab}, desk_no=st.session_state.get("desk_no", 0) + 1)
    st.rerun()

def acc_head(us, acc, title, right="", more=""):
    """계좌 이름 줄. 누르면 종목을 추가하고 고치는 창이 열림"""
    key = hashlib.md5(f"{us}_{acc}_{title}".encode()).hexdigest()[:10]
    with keyed(f"card_acc_{key}"):
        st.markdown(f"<div style='display:flex;flex-wrap:wrap;justify-content:space-between;align-items:baseline;gap:2px 10px;background:#94a3b822;border-radius:10px;padding:10px'>"
                    f"<b style='font-size:16px'>{html.escape(title)} <span style='font-size:13px;font-weight:600;color:#8a6a2c;white-space:nowrap'>추가 · 고치기 ›</span></b>{right}{more}</div>", unsafe_allow_html=True)
        if GIST_TOKEN and st.button(f"{title} 추가 고치기", key=f"acc_go_{key}"):
            open_desk(us, acc)

def empty_heads(us, rows, broker=None):
    """아직 종목이 없는 계좌들의 이름 줄. broker가 없으면 종목이 하나도 없는 증권사만"""
    used, seen = {flat(x["acc"]) for x in rows}, {split_acc(x["acc"])[0] for x in rows}
    cash = {} if us else {a: v for a, v in cash_left(rows, load_money()).items() if a in idle_accs(rows, load_money()) and v}
    for a in sorted(set(made_accs(us)) | set(cash)):
        b, n = split_acc(a)
        if flat(a) not in used and (b == broker if broker else b not in seen or a in cash):
            acc_head(us, a, f"{b} {acc_label(n)}", f"<span style='font-size:13px;opacity:.7'>{f'종목 없음 · 예수금 {cash[a]:,.0f}원' if a in cash else '아직 종목이 없어요'}</span>")

def desk_view(us, first, tab):
    """계좌 창: 계좌를 고르고 그 계좌의 종목만 추가하고 고침"""
    try:
        rows = load_rows()[0]
        items = load_us() if us else rows
    except StoreError as e:
        st.error(str(e))
        return
    broker, no = split_acc(first)[0], st.session_state.get("desk_no", 0)
    accs = sorted({a for a in [x["acc"] for x in items] + made_accs(us) + [first] + ([] if us else list(idle_accs(rows, load_money()))) if split_acc(a)[0] == broker})
    names, acc = [split_acc(a)[1] for a in accs], first
    if len(accs) > 1:
        got = st.pills("계좌", names, default=split_acc(first)[1], format_func=acc_label, key=f"desk_acc_{no}", label_visibility="collapsed")
        acc = accs[names.index(got)] if got in names else first
    mine = [i for i, x in enumerate(items) if flat(x["acc"]) == flat(acc)]
    menu = ["종목 추가"] + (["고치기"] if mine else []) + (["팔기"] if mine and not us else []) + ((["모으기", "배당"] if mine else []) if us else ["투자금액", "입금 · 인출"])
    what = st.pills("할 일", menu, default=tab if tab in menu else menu[0], key=f"desk_tab_{no}_{len(menu)}", label_visibility="collapsed") or menu[0]
    if us:
        {"종목 추가": us_add, "고치기": us_edit, "모으기": plan_form, "배당": us_div}[what](items, mine, acc, no)
    else:
        {"종목 추가": kr_add, "고치기": kr_edit, "팔기": kr_sell, "투자금액": kr_money, "입금 · 인출": kr_move}[what](items, mine, acc, no)
    said = st.session_state.pop("desk_said", None)
    if said:
        st.success(said)
    with st.expander("계좌 이름 바꾸기"):
        now = split_acc(acc)[1]
        with st.form(f"name_{no}_{acc}", border=False):
            typed = st.text_input("계좌 이름", acc_label(now) if now else "", max_chars=15, placeholder="예: 단타용, 배당 모으기", key=f"name_in_{no}_{acc}")
            go = st.form_submit_button("이 이름으로 바꾸기", type="primary", use_container_width=True)
        st.caption("종목과 금액은 그대로 있고 이름만 바뀌어요. 국내와 미국에 같은 이름의 계좌가 있으면 함께 바뀌어요.")
        if go:
            name = clean_name(broker, typed)
            new = join_acc(broker, name)
            try:
                every = [x["acc"] for x in rows + load_us()] + made_accs(False) + made_accs(True) + list(load_money())
                if not name:
                    st.error("계좌 이름을 적어 주세요.")
                elif new == acc:
                    st.info("지금 이름과 같아요.")
                elif flat(new) != flat(acc) and flat(new) in {flat(a) for a in every}:
                    st.error(f"{broker}에 이미 같은 이름의 계좌가 있어요. 다른 이름을 적어 주세요.")
                else:
                    rename_acc(acc, new)
                    st.session_state["desk_said"] = f"계좌 이름을 '{acc_label(name)}'(으)로 바꿨어요."
                    open_desk(us, new)
            except StoreError as e:
                st.error(str(e))
    with st.expander("계좌 더 만들기 · 지우기"):
        c1, c2 = st.columns([3, 1], vertical_alignment="bottom")
        name = clean_name(broker, c1.text_input("새 계좌 이름", max_chars=15, placeholder="예: 단타용, 연금저축", key=f"desk_new_{no}"))
        make = c2.button("만들기", key=f"desk_make_{no}", use_container_width=True)
        drop = not mine and st.button(f"{acc_label(split_acc(acc)[1])} 지우기", key=f"desk_drop_{no}", use_container_width=True)
        if mine:
            st.caption("종목이 있는 계좌는 '고치기'에서 종목을 모두 지운 뒤에 지울 수 있어요.")
        if make and not name:
            st.error("계좌 이름을 적어 주세요.")
        elif make or drop:
            new = join_acc(broker, name) if make else acc
            try:
                made = [a for a in made_accs(us) if flat(a) != flat(new)] + ([new] if make else [])
                # 국내 계좌를 지우면 적어 둔 금액도 같이 지움
                save_money({a: v for a, v in load_money().items() if make or us or flat(a) != flat(new)}, {"@us" if us else "@kr": sorted(set(made))})
            except StoreError as e:
                st.error(str(e))
                return
            if make:
                open_desk(us, new)
            st.rerun()

def desk_dialog(desk):
    title = split_acc(desk["acc"])[0] or "계좌"
    st.dialog(title, width="large")(desk_view)(desk["us"], desk["acc"], desk["tab"])

def kr_add(rows, mine, acc, no):
    try:
        codes = load_codes()
    except Exception:
        codes = {}
    with st.form(f"add_{no}", border=False):
        if codes:
            name = st.selectbox("종목", sorted(codes), index=None, placeholder="종목 이름을 적고 골라요")
            code = codes.get(name, "")
        else:
            name = st.text_input("종목 이름")
            code = st.text_input("종목코드 6자리", max_chars=6)
        c1, c2 = st.columns(2)
        qty = c1.number_input("수량 (주)", min_value=0, value=None, step=1, placeholder="예: 10")
        avg = c2.number_input("산 가격 (원)", min_value=0, value=None, step=1, placeholder="예: 70000")
        go = st.form_submit_button("추가하기", type="primary", use_container_width=True)
    st.caption("이미 있는 종목이면 수량을 더하고 평균 매수가를 다시 계산해요.")
    if go:
        name, code = (name or "").strip(), (code or "").strip().upper()
        if not name or not qty or not avg:
            st.error("종목, 수량, 산 가격을 모두 적어 주세요.")
        elif len(code) != 6:
            st.error("종목코드 6자리를 적어 주세요.")
        else:
            old = next((rows[i] for i in mine if rows[i]["code"] == code), None)
            if old:
                total = old["qty"] + qty
                old["avg"] = round((old["qty"] * old["avg"] + qty * avg) / total, 2)
                old["qty"] = total
                store(rows, f"{name}을(를) 더했어요. 이제 {total:,.0f}주, 평균 {old['avg']:,.0f}원이에요.")
            else:
                store(rows + [{"name": name, "code": code, "qty": float(qty), "avg": float(avg), "acc": acc}], f"{acc}에 {name} {qty:,}주를 추가했어요.")

def move_acc(items, us, acc, key):
    """다른 계좌로 옮길 때 고르는 칸. 계좌가 하나뿐이면 안 보임"""
    accs = sorted({x["acc"] for x in items} | set(made_accs(us)) | {acc})
    return st.selectbox("계좌", accs, index=accs.index(acc), key=key) if len(accs) > 1 else acc

SELL_TAX, SELL_FEE = 0.002, 0.00015  # 증권거래세(농특세 포함, 2026년부터 0.20%)와 온라인 수수료 어림값

def sell_cost(name, amount):
    """팔 때 빠지는 세금과 수수료 어림값. ETF는 거래세가 없음"""
    return round(amount * (SELL_FEE + (0 if is_fund(name) else SELL_TAX)))

def kr_sell(rows, mine, acc, no):
    """판 만큼 수량을 줄이고, 들어온 돈이 예수금에 더해지게 확정손익을 적음"""
    i = st.selectbox("판 종목", mine, key=f"sell_{no}_{acc}", format_func=lambda i: f"{rows[i]['name']} {rows[i]['qty']:,.0f}주")
    x, now = rows[i], price_box("kr")["data"].get(rows[i]["code"])
    with st.form(f"sell_form_{no}_{i}", border=False):
        c1, c2 = st.columns(2)
        qty = c1.number_input("판 수량 (주)", min_value=0, max_value=int(x["qty"]), value=int(x["qty"]), step=1, key=f"sell_q_{no}_{i}")
        price = c2.number_input("판 가격 (1주, 원)", min_value=0.0, value=None, step=1.0, format="%.0f", key=f"sell_p_{no}_{i}",
                                placeholder=f"지금 {now[0]['price']:,.0f}" if now and now[0] else "예: 70000")
        fee = st.text_input("세금 · 수수료 (원)", placeholder="비워 두면 자동으로 계산해요", key=f"sell_f_{no}_{i}")
        go = st.form_submit_button("팔았어요", type="primary", use_container_width=True)
    st.caption(f"평균 {x['avg']:,.0f}원에 산 종목이에요. 여러 번 나눠 파셨으면 평균 판 가격을 적어 주세요. 들어온 돈은 예수금에 저절로 더해지고, 투자금액은 그대로 있어요.")
    if not go:
        return
    paid = read_won(fee) if fee.strip() else None
    if not qty or not price:
        st.error("판 수량과 판 가격을 적어 주세요.")
    elif fee.strip() and paid is None:
        st.error("세금 · 수수료를 숫자로 적어 주세요.")
    else:
        money, got = load_money(), qty * price
        paid = sell_cost(x["name"], got) if paid is None else paid
        gain = round(got - paid - qty * x["avg"])
        old = money.get(acc, [0, 0, 0, 0])
        if not old[0] + old[1]:  # 금액을 안 적은 계좌: 팔기 전 총 매입이 투자금액
            old = [round(sum(rows[k]["qty"] * rows[k]["avg"] for k in mine)), 0, old[2], 0]
        money[acc] = [old[0], old[1], old[2], old[3] + gain]
        left = x["qty"] - qty
        new = rows[:i] + ([{**x, "qty": left}] if left > 0 else []) + rows[i + 1:]
        store(new, f"{x['name']} {qty:,}주를 팔았어요. 들어온 돈 {got - paid:,.0f}원 (세금 · 수수료 {paid:,.0f}원 뺌), 손익 {gain:+,.0f}원이에요. "
              + (f"{left:,.0f}주 남았어요." if left > 0 else "모두 파셨어요."), money)

def kr_edit(rows, mine, acc, no):
    i = st.selectbox("고칠 종목", mine, key=f"which_{no}_{acc}", format_func=lambda i: f"{rows[i]['name']} {rows[i]['qty']:,.0f}주")
    x = rows[i]
    with st.form(f"edit_{no}_{i}", border=False):
        c1, c2 = st.columns(2)
        qty = c1.number_input("수량 (주)", min_value=0.0, value=float(x["qty"]), step=1.0, format="%.0f")
        avg = c2.number_input("평균 매수가 (원)", min_value=0.0, value=float(x["avg"]), step=1.0, format="%.0f")
        to = move_acc(rows, False, x["acc"], f"move_{no}_{i}")
        c3, c4 = st.columns(2)
        keep = c3.form_submit_button("고친 내용 저장", type="primary", use_container_width=True)
        drop = c4.form_submit_button("이 종목 지우기", use_container_width=True)
    st.caption("파신 것은 여기서 고치지 말고 위의 **팔기**에 적어 주세요. 그래야 예수금과 손익이 맞아요.")
    if drop or (keep and qty == 0):
        store(rows[:i] + rows[i + 1:], f"{x['name']}을(를) 지웠어요.")
    elif keep:
        if avg <= 0:
            st.error("평균 매수가를 적어 주세요.")
        else:
            rows[i] = {**x, "qty": qty, "avg": avg, "acc": to}
            store(rows, f"{x['name']}을(를) 고쳤어요.")

def keep_money(money, said):
    """계좌 금액을 저장하고 화면을 새로 그림"""
    try:
        save_money(money)
    except StoreError as e:
        st.error(str(e))
    else:
        st.session_state.update(undo=None, said=said, form_no=st.session_state.get("form_no", 0) + 1)
        st.rerun()

def kr_money(rows, mine, acc, no):
    money, left = load_money(), cash_left(rows, load_money()).get(acc)
    old, cost = money.get(acc, [0, 0, 0, 0]), sum(rows[i]["qty"] * rows[i]["avg"] for i in mine)
    have = [old[0], old[1], old[2], max(left or 0, 0)]
    with st.form(f"money_{no}_{acc}", border=False):
        typed = [st.text_input(t, f"{have[k]:,.0f}" if have[k] or (k == 3 and left is not None) else "", placeholder=hint, key=f"won_{no}_{k}_{acc}")
                 for k, (t, hint) in enumerate((("투자금액 (원금)", f"자동: {cost:,.0f}" if mine else "예: 2000만"), ("추가 투입금액", "예: 300만"),
                                                ("인출한 돈", "예: 500만"), ("지금 예수금", "증권사 앱의 예수금")))]
        go = st.form_submit_button("저장하기", type="primary", use_container_width=True)
    st.caption("**원금과 지금 예수금**을 적으면 팔아서 생긴 손익은 저절로 계산돼요. 예수금이 없으면 0을 적어 주세요. 원금을 모르면 비워 두세요. 총 매입 + 예수금으로 넣어 드려요.")
    st.caption("3000만, 1억 6천만처럼 적어도 돼요. 앞으로 넣거나 빼는 돈은 위의 **입금 · 인출**이 편해요.")
    if go:
        base, extra, took, cash = new = [read_won(t) for t in typed]
        if None in new:
            st.error("금액을 읽지 못했어요. 숫자나 3000만처럼 적어 주세요.")
            return
        if not typed[3].strip():
            fix = 0  # 지우면 다시 자동
        elif left is not None and cash == have[3] and base == old[0] and base + extra:
            fix = old[3]  # 추가 투입금액이나 인출한 돈만 바꿈: 예수금이 따라 움직임
        else:
            fix = round(cash + cost + took - base - extra)  # 적은 원금과 예수금에 맞춤
        keep = {a: v for a, v in money.items() if a != acc}
        if base or extra or took or fix:
            keep[acc] = [base, extra, took, fix]
        keep_money(keep, f"{acc}의 금액을 저장했어요.")

def kr_move(rows, mine, acc, no):
    """증권 계좌에 돈을 넣거나 뺀 것. 누를 때마다 더해짐"""
    money, left = load_money(), cash_left(rows, load_money()).get(acc)
    if left is None:
        st.info("먼저 위의 **투자금액**에서 지금 예수금을 적어 주세요. 그래야 넣고 뺀 돈을 계산할 수 있어요.")
        return
    old = money[acc]
    st.markdown(f"지금 예수금 **{left:,.0f}원**" + (f" · 지금까지 인출 {old[2]:,.0f}원" if old[2] else ""))
    with st.form(f"move_money_{no}_{acc}", border=False):
        typed = st.text_input("금액", placeholder="예: 300만", key=f"move_won_{no}_{acc}")
        c1, c2 = st.columns(2)
        put = c1.form_submit_button("입금했어요", use_container_width=True)
        take = c2.form_submit_button("인출했어요", use_container_width=True)
    st.caption("입금은 투자금액에 더해지고, 인출은 손실로 치지 않고 따로 세요.")
    if put or take:
        won = read_won(typed)
        if not won:
            st.error("금액을 숫자나 300만처럼 적어 주세요.")
        elif take and won > left:
            st.error(f"예수금 {left:,.0f}원보다 많아요. 예수금이 증권사 앱과 다르면 투자금액에서 먼저 고쳐 주세요.")
        else:
            money[acc] = [old[0], old[1] + (won if put else 0), old[2] + (won if take else 0), old[3]]
            keep_money(money, f"{acc}에 {won:,.0f}원을 입금했어요." if put else f"{acc}에서 {won:,.0f}원을 인출했어요.")

def bulk_box():
    """자산노트에서 복사한 목록으로 통째로 바꾸기. 거의 쓰지 않아서 맨 아래에 둠"""
    if not GIST_TOKEN:
        return
    no = st.session_state.get("form_no", 0)
    with st.expander("목록 통째로 바꾸기"):
        with st.form(f"bulk_{no}", border=False):
            text = st.text_area("자산노트에서 복사한 내용을 붙여넣으세요", height=150, help="주식 탭의 '실시간 대시보드용 종목 복사'")
            go = st.form_submit_button("지금 목록을 이걸로 모두 바꾸기", type="primary", use_container_width=True)
        if go:
            new, bad = parse_stocks(text)
            if bad or not new:
                st.error("읽지 못한 줄이 있어요: " + " / ".join(bad) if bad else "종목을 찾지 못했어요.")
            else:
                store(new, f"{len(new)}종목으로 바꿨어요.")

@st.cache_resource
def price_box(group):
    return {"data": {}, "seen": set(), "busy": False, "tried": 0.0, "lock": threading.Lock()}

def fetch_prices(client, codes, box):
    """시세를 받아 box에 {코드: (시세, 받은 시각)}으로 넣음. 3종목씩 한꺼번에"""
    def one(code):
        price = client.get_price(code)
        if price:
            box["data"][code] = (price, time.time())
        time.sleep(0.06)
        return price
    with ThreadPoolExecutor(3) as pool:
        failed = [c for c, v in zip(codes, pool.map(one, codes)) if not v]
    for wait in (0.4, 1.0):  # 실패한 종목은 두 번까지 다시
        if failed and len(failed) < 30:
            time.sleep(wait)
            failed = [c for c in failed if not one(c)]

def live_prices(codes, group="kr"):
    """가지고 있는 시세를 바로 돌려주고 새 시세는 뒤에서 받음. 화면이 기다리지 않게.
    90초 넘은 시세는 쓰지 않고 새로 받을 때까지 기다림. 여러 화면을 열어도 4초에 한 번만 조회"""
    client, box = get_kis_client(), price_box(group)
    fresh = lambda: {c: box["data"][c] for c in codes if c in box["data"] and time.time() - box["data"][c][1] < 90}
    have = fresh()
    # 처음 보는 종목이거나 쓸 시세가 하나도 없을 때만 기다림
    missing = [c for c in codes if c not in have and (not have or c not in box["seen"])]
    if missing:
        if not client.authenticate():
            return None
        box["tried"] = time.time()
        fetch_prices(client, missing, box)
        box["seen"].update(missing)
        have = fresh()
    with box["lock"]:
        start = not box["busy"] and time.time() - box["tried"] > 4
        if start:
            box["busy"], box["tried"] = True, time.time()
    if start:
        def work():
            try:
                if client.authenticate():
                    fetch_prices(client, codes, box)
            finally:
                box["busy"] = False
        threading.Thread(target=work, daemon=True).start()
    return have

def market_open():
    now = dt.now(KST)
    return now.weekday() < 5 and datetime.time(8, 0) <= now.time() <= datetime.time(20, 0)

def color(v):  # 오르면 빨강, 내리면 파랑
    return "#e5383b" if v > 0 else "#2f7bf6" if v < 0 else "#8690a0"

def box(label, value, sub="", v=0):
    return (f"<div style='flex:1 1 0;min-width:0;border:1px solid #94a3b855;border-radius:12px;padding:8px 6px;text-align:center'>"
            f"<div style='font-size:13px;opacity:.75'>{label}</div>"
            f"<div style='font-size:clamp(14px,4vw,22px);font-weight:700;white-space:nowrap;color:{color(v) if v else 'inherit'}'>{value}</div>"
            f"<div style='font-size:13px;color:{color(v)}'>{sub}</div></div>")

@st.cache_data(ttl=60, show_spinner="차트를 불러오는 중...")
def chart_kept(code):
    """일봉과 지표. 1분에 한 번만 다시 받음"""
    client = get_kis_client()
    rows = (client.get_us_chart if ":" in code else client.get_daily_chart)(code) if client.authenticate() else None
    if not rows or len(rows) < 2:
        raise LookupError(code)  # 못 받은 것은 기억하지 않고 다음에 다시 받음
    df = pd.DataFrame(rows)
    close = df["close"].to_numpy()
    df["open"] = df["open"].where(df["open"] > 0, df["close"])
    df["mid"], df["upper"], df["lower"] = calc_bollinger(close, 20, 3)
    df["ma5"] = df["close"].rolling(5).mean()
    df["macd"], df["signal"], df["hist"] = calc_macd(close)
    df["day"] = df["date"].str[4:6] + "/" + df["date"].str[6:8]
    df["up"] = df["close"] >= df["open"]
    return df.reset_index(drop=True), check_bb3_macd(rows)

def chart_data(code):
    try:
        return chart_kept(code)
    except LookupError:
        return None, None

def yang_state(rows):
    """양선(26일 최고·최저의 가운데)과 음선(52일 가운데를 25일 앞으로)의 지금 상태. 자료가 모자라면 None"""
    if not rows or len(rows) < 80:
        return None
    high = np.array([x["high"] or x["close"] for x in rows], float)
    low = np.array([x["low"] or x["close"] for x in rows], float)
    mid = lambda i, n: (high[i - n + 1:i + 1].max() + low[i - n + 1:i + 1].min()) / 2
    days = range(76, len(rows))
    yang, eum = [mid(i, 26) for i in days], [mid(i - 25, 52) for i in days]
    above, close = [a > b for a, b in zip(yang, eum)], rows[-1]["close"]
    since = next((k for k, v in enumerate(reversed(above)) if not v), None)  # 0이면 지금 아래, 1이면 오늘 통과
    over = (close / yang[-1] - 1) * 100
    gap = (yang[-1] / eum[-1] - 1) * 100
    if above[-1]:
        when = f"{len(above)}일 넘게 전에" if since is None else "오늘" if since == 1 else f"{since - 1}일 전에"
        text = f"양선이 음선을 {when} 위로 통과했고, 주가는 양선 {'위' if over > 0 else '아래'}"
    else:
        text = f"양선이 아직 음선 아래 ({gap:+.1f}%), 주가는 양선 {'위' if over > 0 else '아래'}"
    return {"yang": yang[-1], "eum": eum[-1], "above": above[-1], "since": since, "over": over, "gap": gap, "text": text}

def yang_trades(rows, cost):
    """양선·음선 방법을 지난 시세에 그대로 해 봄. rows는 옛날부터 [(날짜, 시, 고, 저, 종)], cost는 한 번 사고파는 비용(%)
    사기: 양선이 음선을 위로 통과한 뒤 종가가 양선 위인 첫날의 다음 날 시가 (통과 한 번에 한 번만). 팔기: 종가가 양선 아래로 내려온 다음 날 시가"""
    if len(rows) < 120:
        return None
    day = [x[0] for x in rows]
    o, h, l, c = (np.array([x[k] for x in rows], float) for k in (1, 2, 3, 4))
    mid = lambda n: (pd.Series(h).rolling(n).max() + pd.Series(l).rolling(n).min()).to_numpy() / 2
    yang, eum = mid(26), pd.Series(mid(52)).shift(25).to_numpy()
    first, last = 76, len(rows) - 1
    trades, hold, ready, money, worst, peak = [], None, False, 1.0, 0.0, 1.0
    for i in range(first + 1, last + 1):
        if hold:  # 가진 동안 날마다 평가해서 가장 크게 줄었을 때를 잼
            now = money * c[i] / hold["price"]
            peak = max(peak, now)
            worst = min(worst, now / peak - 1)
        above = yang[i] > eum[i]
        if above and not yang[i - 1] > eum[i - 1]:
            ready = True
        if not above:
            ready = False
        if i == last:
            break
        if hold:
            if c[i] < yang[i]:
                gain = o[i + 1] / hold["price"] * (1 - cost / 100) - 1
                money *= 1 + gain
                peak = max(peak, money)
                worst = min(worst, money / peak - 1)
                trades.append({"buy": hold["day"], "sell": day[i + 1], "days": i + 1 - hold["i"], "gain": gain * 100})
                hold = None
        elif ready and c[i] > yang[i]:
            hold, ready = {"day": day[i + 1], "i": i + 1, "price": o[i + 1]}, False
    path = np.concatenate([[o[first + 1]], c[first + 1:]])  # 그냥 들고 있었을 때 가장 크게 줄었던 때
    stay_drop = float((path / np.maximum.accumulate(path) - 1).min() * 100)
    keep = None
    if hold:
        keep = {"buy": hold["day"], "gain": (c[last] / hold["price"] - 1) * 100}
        money *= c[last] / hold["price"]
    return {"trades": trades, "keep": keep, "total": (money - 1) * 100, "worst": worst * 100, "stay": (c[last] / o[first + 1] - 1) * 100, "drop": stay_drop, "from": day[first + 1], "to": day[last]}

def eum_state(rows):
    """신음양: 음(검정, 26일 최고·최저의 가운데)과 양(분홍, 52일 최고·최저의 가운데)의 지금 상태. 자료가 모자라면 None"""
    if not rows or len(rows) < 60:
        return None
    high = np.array([x["high"] or x["close"] for x in rows], float)
    low = np.array([x["low"] or x["close"] for x in rows], float)
    close = np.array([x["close"] for x in rows], float)
    mid = lambda i, n: (high[i - n + 1:i + 1].max() + low[i - n + 1:i + 1].min()) / 2
    days = range(51, len(rows))
    eum, yang, c = np.array([mid(i, 26) for i in days]), np.array([mid(i, 52) for i in days]), close[51:]
    up, on, under = eum > yang, c >= eum, c < np.minimum(eum, yang)
    run = lambda v: next((k for k, x in enumerate(v[::-1]) if not x), None)  # 며칠째인지. 0이면 아님, 1이면 오늘부터, None이면 처음부터
    since, crash = run(up), run(under)
    since_text = "오래전부터" if since is None else "오늘부터" if since == 1 else f"{since - 1}일 전부터"
    touch = bool((low[-3:] <= eum[-3:] * 1.02).any()) and c[-1] <= eum[-1] * 1.05
    if under[-1]:
        spot, text = "crash", "주가가 두 선 아래예요. 폭락 주의 자리"
    elif up[-1] and on[-1]:
        spot = "pull" if touch else "hold"
        text = f"{since_text} 상승 추세 (검정이 분홍 위). " + ("검정선 근처의 눌림목 자리" if touch else "검정선을 깨기 전까지 기다리는 자리")
    elif up[-1]:
        spot, text = "break", "상승 추세였지만 주가가 검정선을 깼어요. 정리하는 자리"
    else:
        spot, text = "wait", "검정선이 아직 분홍선 위로 올라가지 않았어요. 기다리는 자리"
    return {"eum": eum[-1], "yang": yang[-1], "above": bool(up[-1]), "since": since, "crash": crash, "spot": spot, "broke": run(~on),
            "over": (c[-1] / eum[-1] - 1) * 100, "gap": (eum[-1] / yang[-1] - 1) * 100, "text": text}

def eum_trades(rows, cost):
    """신음양 방법을 지난 시세에 그대로 해 봄. rows는 옛날부터 [(날짜, 시, 고, 저, 종)], cost는 한 번 사고파는 비용(%)
    사기: 검정이 분홍 위이고 종가가 검정 위인 날의 다음 날 시가. 팔기: 종가가 검정 아래로 내려온 다음 날 시가"""
    if len(rows) < 120:
        return None
    day = [x[0] for x in rows]
    o, h, l, c = (np.array([x[k] for x in rows], float) for k in (1, 2, 3, 4))
    mid = lambda n: (pd.Series(h).rolling(n).max() + pd.Series(l).rolling(n).min()).to_numpy() / 2
    eum, yang = mid(26), mid(52)
    first, last = 51, len(rows) - 1
    trades, hold, money, worst, peak = [], None, 1.0, 0.0, 1.0
    for i in range(first, last + 1):
        if hold:  # 가진 동안 날마다 평가해서 가장 크게 줄었을 때를 잼
            now = money * c[i] / hold["price"]
            peak = max(peak, now)
            worst = min(worst, now / peak - 1)
        if i == last:
            break
        if hold:
            if c[i] < eum[i]:
                gain = o[i + 1] / hold["price"] * (1 - cost / 100) - 1
                money *= 1 + gain
                peak = max(peak, money)
                worst = min(worst, money / peak - 1)
                trades.append({"buy": hold["day"], "sell": day[i + 1], "days": i + 1 - hold["i"], "gain": gain * 100})
                hold = None
        elif eum[i] > yang[i] and c[i] > eum[i]:
            hold = {"day": day[i + 1], "i": i + 1, "price": o[i + 1]}
    path = np.concatenate([[o[first + 1]], c[first + 1:]])  # 그냥 들고 있었을 때 가장 크게 줄었던 때
    stay_drop = float((path / np.maximum.accumulate(path) - 1).min() * 100)
    keep = None
    if hold:
        keep = {"buy": hold["day"], "gain": (c[last] / hold["price"] - 1) * 100}
        money *= c[last] / hold["price"]
    return {"trades": trades, "keep": keep, "total": (money - 1) * 100, "worst": worst * 100, "stay": (c[last] / o[first + 1] - 1) * 100, "drop": stay_drop, "from": day[first + 1], "to": day[last]}

def five_years(client, code):
    """옛날 일봉과 최근 일봉을 이어 붙임"""
    text, when = past_box()["data"].get(code, ("", 0))
    if time.time() - when > 43200:
        text = fetch_past(client, code) or text
    new = (client.get_us_chart if ":" in code else client.get_daily_chart)(code)
    if not text or not new:
        return []
    out = {}
    for x in (text + ";" + day_text(new)).split(";"):
        p = x.split(",")
        out[p[0]] = ("20" + p[0], *map(float, p[1:5]))
    return [out[k] for k in sorted(out)]

def test_cost(code):
    return 0.5 if ":" in code else 0.25

def dots(d):
    return f"{d[2:4]}.{d[4:6]}.{d[6:]}"

def test_numbers(trades):
    """거래 목록의 성적: 횟수, 이긴 비율, 평균 이익, 평균 손실, 한 번 평균"""
    win, lose = [t["gain"] for t in trades if t["gain"] > 0], [t["gain"] for t in trades if t["gain"] <= 0]
    avg = lambda v: sum(v) / len(v) if v else 0.0
    return len(trades), len(win), len(win) / len(trades) * 100 if trades else 0.0, avg(win), avg(lose), avg(win + lose)

def test_table(cells):
    """이름과 값을 두 칸씩 보여주는 표. 값은 (글, 색을 정할 숫자나 None)"""
    line = "".join(f"<div style='padding:8px 10px;border:1px solid #94a3b833;border-radius:10px'><div style='font-size:12px;opacity:.65'>{a}</div>"
                   f"<div style='font-size:17px;font-weight:700{';color:' + color(v) if v is not None else ''}'>{b}</div></div>" for a, b, v in cells)
    st.markdown(f"<div style='display:grid;grid-template-columns:1fr 1fr;gap:6px;margin:4px 0 10px'>{line}</div>", unsafe_allow_html=True)

@st.fragment
def yang_test_one(code, where, neo=False):
    """차트 밑의 단추: 이 종목에서 지난 5년 동안 통했는지"""
    key, trades = f"{'yn' if neo else 'yt'}_{where}_{code}", eum_trades if neo else yang_trades
    if st.button("신음양 5년 검증" if neo else "음양 5년 검증", key=f"{key}_go"):
        client = ready_client()
        if client:
            with st.spinner("5년 치 시세로 계산하는 중..."):
                st.session_state[key] = trades(five_years(client, code), test_cost(code)) or "short"
    got = st.session_state.get(key)
    if got == "short":
        st.info("시세를 못 받았거나 상장한 지 얼마 안 돼서 계산할 수 없어요.")
    elif got and "drop" in got:
        n, win, rate, up, down, avg = test_numbers(got["trades"])
        st.markdown(f"**{dots(got['from'])} ~ {dots(got['to'])}, 이 방법대로 했다면**")
        test_table([("이 방법 수익률", f"{got['total']:+.1f}%", got["total"]), ("그냥 들고 있었다면", f"{got['stay']:+.1f}%", got["stay"]),
                    ("사고판 횟수", f"{n}번 중 {win}번 이익", None), ("이긴 비율", f"{rate:.0f}%", None),
                    ("이익일 때 평균", f"{up:+.1f}%" if win else "없음", up), ("손실일 때 평균", f"{down:+.1f}%" if win < n else "없음", down),
                    ("가장 크게 줄었을 때", f"{got['worst']:.1f}%", got["worst"]), ("들고 있었으면 가장 크게", f"{got['drop']:.1f}%", got["drop"]),
                    ("한 번에 평균", f"{avg:+.1f}%", avg)])
        if got["keep"]:
            st.caption(f"{dots(got['keep']['buy'])}에 사서 지금도 가지고 있는 중이에요 ({got['keep']['gain']:+.1f}%). 횟수에는 넣지 않았어요.")
        if got["trades"]:
            with st.expander("사고판 날 보기"):
                line = "<div style='display:flex;justify-content:space-between;gap:8px;padding:5px 2px;border-bottom:1px solid #94a3b833;font-size:14px'><span>{}</span><b style='color:{}'>{:+.1f}%</b></div>"
                st.markdown("".join(line.format(f"{dots(t['buy'])} → {dots(t['sell'])} <span style='opacity:.6'>{t['days']}일</span>", color(t["gain"]), t["gain"]) for t in reversed(got["trades"])), unsafe_allow_html=True)
        st.caption(f"신호가 난 다음 날 시가에 사고팔고, 한 번에 비용 {test_cost(code)}%를 뺀 계산이에요. " + ("10번도 안 되는 결과는 우연일 수 있어요. " if n < 10 else "") + "지난 성적이 앞으로도 그렇다는 뜻은 아니에요.")

@st.fragment
def yang_test_many(us=False, neo=False):
    """여러 종목을 한꺼번에 검증"""
    me = ("uyn_all" if us else "yn_all") if neo else "uyt_all" if us else "yt_all"
    count = st.slider("검증할 종목 수 (거래대금 순)", 10, 100, 30, 10, key=f"{me}_n")
    st.caption(f"종목마다 5년 치를 받아서 {count}종목이면 {max(1, round(count * 2 / 60))}~{max(2, round(count * 4 / 60))}분쯤 걸려요. 끝날 때까지 화면을 닫지 마세요.")
    if st.button("5년 검증 시작", key=f"{me}_go", type="primary"):
        client = ready_client()
        if client:
            bar = st.progress(0.0, "종목을 고르는 중...")
            top, done = (client.us_rank("amount") if us else client.by_amount())[:count], []
            for i, x in enumerate(top):
                bar.progress((i + 1) / len(top), f"{x['name']} ({i + 1}/{len(top)})")
                try:
                    res = (eum_trades if neo else yang_trades)(five_years(client, x["code"]), test_cost(x["code"]))
                except (ValueError, IndexError):
                    res = None
                if res:
                    done.append({"name": x["name"], "code": x["code"], **res})
            bar.empty()
            if not top:
                nothing(client)
            else:
                st.session_state[me] = {"done": done, "skip": len(top) - len(done), "time": f"{dt.now(KST):%m월 %d일 %H:%M}"}
    got = st.session_state.get(me)
    if not got:
        return
    done = [d for d in got["done"] if "drop" in d]
    if not done:
        st.info("계산할 수 있는 종목이 없었어요. 잠시 뒤 다시 해 주세요.")
        return
    every = [t for d in done for t in d["trades"]]
    n, win, rate, up, down, avg = test_numbers(every)
    mean = lambda k: sum(d[k] for d in done) / len(done)
    middle = lambda k: float(np.median([d[k] for d in done]))
    better = sum(d["total"] > d["stay"] for d in done)
    st.markdown(f"**{len(done)}종목, 모두 {n:,}번 사고팔았을 때** ({got['time']})" + (f", 자료가 모자란 {got['skip']}종목은 뺐어요" if got["skip"] else ""))
    test_table([("이긴 비율", f"{rate:.0f}% ({win}/{n})", None), ("한 번에 평균", f"{avg:+.2f}%", avg),
                ("이익일 때 평균", f"{up:+.1f}%" if win else "없음", up), ("손실일 때 평균", f"{down:+.1f}%" if win < n else "없음", down),
                ("이 방법, 가운데 종목", f"{middle('total'):+.1f}%", middle("total")), ("들고 있기, 가운데 종목", f"{middle('stay'):+.1f}%", middle("stay")),
                ("이 방법, 전체 평균", f"{mean('total'):+.1f}%", mean("total")), ("들고 있기, 전체 평균", f"{mean('stay'):+.1f}%", mean("stay")),
                ("가장 크게 줄었을 때 평균", f"{mean('worst'):.1f}%", mean("worst")), ("들고 있었으면 평균", f"{mean('drop'):.1f}%", mean("drop")),
                ("들고 있기를 이긴 종목", f"{len(done)}개 중 {better}개", None)])
    line = "<div style='display:flex;justify-content:space-between;gap:8px;padding:5px 2px;border-bottom:1px solid #94a3b833;font-size:14px'><span>{}</span><span>{}</span></div>"
    paint = lambda v: f"<b style='color:{color(v)}'>{v:+.1f}%</b>"
    years = {}
    for t in every:
        years.setdefault(t["buy"][:4], []).append(t)
    st.markdown("**산 해마다 한 번 평균**")
    st.markdown("".join(line.format(f"{y}년 <span style='opacity:.6'>{len(v)}번, 이긴 비율 {test_numbers(v)[2]:.0f}%</span>", paint(test_numbers(v)[5])) for y, v in sorted(years.items(), reverse=True)), unsafe_allow_html=True)
    with st.expander("종목마다 보기"):
        st.caption("이 방법 수익률 / 그냥 들고 있었을 때")
        st.markdown("".join(line.format(f"{html.escape(d['name'])} <span style='opacity:.6'>{len(d['trades'])}번</span>", f"{paint(d['total'])} / {paint(d['stay'])}") for d in sorted(done, key=lambda d: -d["total"])), unsafe_allow_html=True)
    st.caption(f"신호가 난 다음 날 시가에 사고팔고 한 번에 비용 {0.5 if us else 0.25}%를 뺐어요. **지금 거래대금이 많은 종목**으로 계산해서, 이미 오른 종목이 많이 들어가 실제보다 좋게 나와요. "
               "그래서 수익률만 보지 말고 '들고 있기'와 비교해 보세요. 지난 성적이 앞으로도 그렇다는 뜻은 아니에요.")

def frame(page, height):
    try:
        st.iframe(page, height=height)
    except AttributeError:  # 옛날 Streamlit
        import streamlit.components.v1 as components
        components.html(page, height=height)

@st.cache_resource
def past_box():
    return {"data": {}, "tried": {}, "busy": set(), "lock": threading.Lock()}

def past_days(code):
    """약 5년 치 옛날 일봉을 뒤에서 받아 둠. 아직이면 빈 글. 하루에 한 번만 다시 받음"""
    box, now, client = past_box(), time.time(), get_kis_client()
    text, when = box["data"].get(code, ("", 0))
    with box["lock"]:
        go = now - when > 43200 and code not in box["busy"] and now - box["tried"].get(code, 0) > 60
        if go:
            box["busy"].add(code)
            box["tried"][code] = now
    if go:
        def work():
            try:
                fetch_past(client, code)
            finally:
                box["busy"].discard(code)
        threading.Thread(target=work, daemon=True).start()
    return text

def fetch_past(client, code):
    """약 5년 치 일봉을 받아 past_box에 넣고 글로 돌려줌. 못 받으면 빈 글"""
    box = past_box()
    def one(k):
        if time.time() < client.box.get("slow", 0):
            time.sleep(1.5)  # 서버가 바쁠 때는 지금 보는 차트가 먼저 나오게 천천히 받음
        until = datetime.datetime.now() - datetime.timedelta(days=100 + 135 * k)
        for _ in range(3):
            rows = (client.get_us_chart if ":" in code else client.get_daily_chart)(code, until=until)
            time.sleep(0.1)
            if rows is not None:
                return rows
            time.sleep(0.4)
        return None
    out = {}
    if client.authenticate():
        with ThreadPoolExecutor(3) as pool:
            for part in pool.map(one, range(13)):
                if part is None:
                    break  # 빈 구간이 생기지 않게 여기까지만
                out.update({x["date"]: x for x in part})
    if not out:
        return ""
    text = day_text(out[d] for d in sorted(out))
    box["data"][code] = (text, time.time())
    for old in list(box["data"])[:-40]:
        box["data"].pop(old, None)
    return text

def day_text(rows):
    n = lambda v: f"{v:.4f}".rstrip("0").rstrip(".")
    return ";".join(",".join([x["date"][2:]] + [n(x[k] or x["close"]) for k in ("open", "high", "low", "close")] + [f"{x['vol']:.0f}"]) for x in rows)

@st.cache_resource
def minute_box():
    return {"data": {}, "full": {}, "tried": {}, "busy": set(), "lock": threading.Lock()}

def kr_day(client, code, date):
    """하루치 국내 1분봉. 끝까지 받지 못하면 None"""
    out, hour = {}, "153000"
    for _ in range(14):
        part = client.get_minutes(code, date, hour)
        time.sleep(0.08)
        if part is None:
            return None
        new = {k: v for k, v in part.items() if k not in out}
        if not new:
            break
        out.update(new)
        first = min(out)[-4:]
        if first <= "0900":
            break
        hour = (datetime.datetime.strptime(first, "%H%M") - datetime.timedelta(minutes=1)).strftime("%H%M%S")
    return out

def pack(rows, size):
    """분봉을 size분씩 묶어 차트가 읽을 글로"""
    out = {}
    for k in sorted(rows):
        o, h, l, c, v = rows[k]
        slot = f"{k[:8]}{int(k[8:]) // size * size:02d}"
        a = out.get(slot)
        out[slot] = [a[0], max(a[1], h), min(a[2], l), c, a[4] + v] if a else [o, h, l, c, v]
    n = lambda v: f"{v:.4f}".rstrip("0").rstrip(".")
    return ";".join(",".join([k] + [n(x) for x in v[:4]] + [f"{v[4]:.0f}"]) for k, v in out.items())

def minute_text(code, dates):
    """(최근 5거래일 3분봉, 최근 20거래일 15분봉). 뒤에서 받아 두고, 그 뒤로는 1분마다 새 것만 더함"""
    box, now, client = minute_box(), time.time(), get_kis_client()
    rows = box["data"].get(code, {})
    with box["lock"]:
        go = now - box["tried"].get(code, 0) > 60 and code not in box["busy"]
        if go:
            box["busy"].add(code)
            box["tried"][code] = now
    if go:
        def work():
            try:
                if not client.authenticate():
                    return
                have = dict(box["data"].get(code, {}))
                if ":" in code:
                    for size, slot, pages in ((3, code, 6), (15, code + "|15", 5)):
                        have, before = dict(box["data"].get(slot, {})), ""
                        for _ in range(1 if have else pages):
                            got = client.get_us_minutes(code, before, size)
                            time.sleep(0.1)
                            if not got or not got[0]:
                                break
                            have.update(got[0])
                            before = got[1]
                            box["data"][slot] = dict(have)
                else:
                    full, today = box["full"].setdefault(code, set()), dt.now(KST).strftime("%Y%m%d")
                    for date in sorted(dates[-20:], reverse=True):  # 최근 날부터 보이게
                        if date in full:
                            if date != today:
                                continue
                            part = client.get_minutes(code, date, min(dt.now(KST).strftime("%H%M%S"), "153000"))
                        else:
                            part = kr_day(client, code, date)
                            if part:
                                full.add(date)
                        if part:
                            have.update(part)
                            box["data"][code] = dict(have)
                for old in list(box["data"])[:-20]:
                    box["data"].pop(old, None)
                    box["full"].pop(old, None)
            finally:
                box["busy"].discard(code)
        threading.Thread(target=work, daemon=True).start()
    if ":" in code:
        return pack(rows, 3), pack(box["data"].get(code + "|15", {}), 15)
    days = sorted({k[:6] for k in rows})
    return pack({k: v for k, v in rows.items() if k[:6] >= days[-5:][0]} if days else {}, 3), pack(rows, 15)

@st.fragment(run_every=5)
def chart_feed(code, key):
    """차트가 읽어 갈 숫자를 화면에 숨겨 둠. 차트 창은 그대로라 늘려 본 상태가 유지됨"""
    df, _ = chart_data(code)
    if df is not None:
        mins, quarter = minute_text(code, df['date'].tolist())
        st.markdown(f"<span class='ch{key}' style='display:none'>{past_days(code)}</span><i class='solo_hide'></i><span class='cm{key}' style='display:none'>{mins}</span><span class='cq{key}' style='display:none'>{quarter}</span><span class='cn{key}' style='display:none'>{day_text(df.to_dict('records'))}</span>", unsafe_allow_html=True)

def draw_chart(row, where="my", token=""):
    df, sig = chart_data(row["code"])
    if df is None:
        st.info("차트를 불러오지 못했어요. 증권사 서버가 잠깐 바쁜 것 같아요.")
        st.button("다시 불러오기", key=f"chart_again_{where}_{row['code']}", type="primary")  # 누르면 화면을 새로 그리면서 다시 받음
        if token:  # 돌려보기 중이면 이 종목은 건너뜀
            with keyed("face_js_skip"):
                frame("<script>try{const h=JSON.parse(sessionStorage.getItem('solo')||'[]');if(h[0]==='" + token + "'&&h[4])setTimeout(()=>{const b=parent.document.querySelector('[class*=\"st-key-solo_next\"] button');b&&b.click()},h[4]*1000)}catch(x){}</script>", 1)
        return
    usd = ":" in row["code"]  # 미국 종목은 달러로
    money = lambda v: f"${v:,.2f}" if usd else f"{v:,.0f}원"
    key = hashlib.md5(f"{where}_{row['code']}".encode()).hexdigest()[:10]
    avg = round(float(row.get("avg") or 0), 4 if usd else 0)
    frame(CHART_PAGE.replace("__KEY__", key).replace("__AVG__", f"{avg:.4f}").replace("__DEC__", "2" if usd else "0").replace("__MODE__", "a" if where.startswith(("watch", "uwatch", "cross", "ucross")) or "light" in where and where.endswith(("_see", "_one")) else "g" if "light" in where else "y" if where in ("yang", "uyang") else "n" if where in ("eum", "ueum") else "b" if where in ("bb3", "ubb3", "bb3b", "ubb3b") else "").replace("__TOK__", token), 732)
    chart_feed(row["code"], key)
    market_feed(key, usd)
    tip = ("분봉은 한국 시간이에요. " if usd else "") + "차트 단추는 여러 개를 같이 켤 수 있고, 켜진 것을 다시 누르면 꺼져요. 두 개부터는 봉이 크게 보이게 아래 보조지표 칸이 숨어요. 음양의 황금색 화살표는 양선이 음선을 위로 통과한 날이에요. BB3와 신음양의 빨강 화살표는 MACD 골든크로스, 신음양의 초록 화살표는 주가가 25일 전 볼린저 상한선(18일)을 위(▲)나 아래(▼)로 통과한 날이에요. 가자의 선은 올라가는 동안 초록, 내려가는 동안 빨강이고, 화살표는 색이 바뀐 날이에요. 그 아래 막대는 3중 EMA 오실레이터로, 0보다 크면 오름세예요. 추세는 같은 선을 13일 오른쪽으로 옮긴 것이라 앞으로 13일의 선까지 미리 나와요. 추세의 노랑 ▲는 진입 타점(먼저달려가 과열로 막 들어가고, 주가가 선 위이고, 신호등이 초록), 파랑 ▼는 신호등이 빨강으로 바뀐 날이에요. 종합은 신호등이 초록이고 음양도 켜지면 ▲로 켜지고(노랑은 사는 자리, 회색은 그날 거래량이 20일 평균보다 적거나 주가가 선보다 20% 넘게 위라 조심할 자리), 신호등이 빨강이 되면 파랑 ▼로 꺼져요. 켜진 동안 선이 초록이에요. 막힘은 전에 값이 꺾인 자리를 연한 띠로 보여줘요. 주황은 위에서 막혔던 자리, 청록은 아래에서 받쳐준 자리이고, 지금 값에서 가장 가까운 것만 나와요. 사고파는 신호는 아니에요. 30EMA는 최근 값을 더 크게 친 30일 평균선(주봉은 30주, 분봉은 30칸)이에요. 시장이 120일선 위인지는 차트 왼쪽 위에 나와요. 오늘 색은 장이 끝나야 정해져요. 두 손가락으로 벌리면 커지고, 옆으로 밀면 예전 차트가 나와요."
    if sig is None or df["signal"].isna().all():
        st.caption(f"상장한 지 얼마 안 돼 가격이 {len(df)}일 치뿐이라 BB3와 MACD는 아직 다 나오지 않아요. {tip}")
        return
    flow_line(row["code"], key)
    last, y, e = df.iloc[-1], yang_state(df.to_dict("records")), eum_state(df.to_dict("records"))
    if e and where not in ("yang", "uyang"):
        st.caption(f"**신음양: {e['text']}** · 음(검정) {money(e['eum'])}, 양(분홍) {money(e['yang'])}")
        yang_test_one(row["code"], where, True)
    if y and where not in ("eum", "ueum"):
        st.caption(f"음양: 양선 {money(y['yang'])}, 음선 {money(y['eum'])}: {y['text']}")
        yang_test_one(row["code"], where)
    st.caption(f"일봉 기준 BB3 하단 {money(last['lower'])} ({'최근 5일 안에 닿음' if sig['bb3_touch'] else '닿지 않음'}), "
               f"5일선 {money(last['ma5'])} ({'위' if last['close'] >= last['ma5'] else '아래'}), MACD {sig['macd_state']}. " + tip)

CHART_PAGE = r"""<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,maximum-scale=1,user-scalable=no">
<style>html,body{overflow:hidden;overscroll-behavior:none;touch-action:pan-y}body{margin:0;font:13px "Source Sans","Noto Sans KR",sans-serif;-webkit-user-select:none;user-select:none}
.b{display:flex;flex-wrap:wrap;gap:6px;height:82px;align-items:flex-start;align-content:flex-start}.b div{display:flex;box-sizing:border-box;flex:1 0 100%;border:1px solid var(--l);border-radius:9px;overflow:hidden}
select,button{height:34px;background:none;color:var(--i);font-size:16px;font-weight:600;font-family:inherit;cursor:pointer}select{border:1px solid var(--l);border-radius:9px;padding:0 6px;max-width:92px}select option{color:#15171a;background:#fff}
button{border:0;padding:0 11px;font-size:14px;color:var(--s)}button.on{background:var(--g);color:var(--w)}#k button.on+button.on{box-shadow:inset 1px 0 0 rgba(255,255,255,.45)}#a{border:1px solid var(--l);border-radius:9px;padding:0 9px;color:var(--i);white-space:nowrap}#a.on{background:var(--g);color:var(--w);border-color:var(--g)}#k button{flex:1;padding:0 2px;white-space:nowrap}@media(max-width:380px){.b{gap:4px}select{max-width:74px;padding:0 1px;font-size:16px}#k button{padding:0 2px;font-size:13px}#a{padding:0 6px}}@media(max-width:345px){#k button{padding:0 1px;font-size:12px}.b{gap:4px}select{max-width:62px;padding:0 1px}button{padding:0 6px;font-size:13px}#a{padding:0 5px}}select:focus-visible,button:focus-visible{outline:2px solid var(--g);outline-offset:-2px}
#o{display:grid;grid-template-columns:1fr 1fr 1fr 1.25fr;height:38px;box-sizing:border-box;margin:0 0 5px;border:1px solid var(--l);border-radius:9px;text-align:center;line-height:16px;padding-top:2px;white-space:nowrap;overflow:hidden}#o div+div{border-left:1px solid var(--l)}#o span{display:block;font-size:11px;color:var(--s)}#o b{font-size:14px}#t{height:21px;line-height:18px;color:var(--s);font-size:12px;overflow:hidden;white-space:nowrap}#t b{color:var(--i);font-size:15px}#z{color:var(--s);font-size:10px;text-align:right;opacity:.7}
#f{display:grid;grid-template-columns:repeat(3,1fr);height:42px;box-sizing:border-box;margin:0 0 5px;border:1px solid var(--l);border-radius:9px;text-align:center;line-height:17px;padding-top:3px;white-space:nowrap;overflow:hidden}#f[hidden]{display:none}#f div+div{border-left:1px solid var(--l)}#f span{font-size:12px;color:var(--s)}#f b{font-size:14px}#f small{display:block;font-size:11px;color:var(--s)}body.fl #c{height:calc(100vh - 211px)}#w{position:relative}#c{height:calc(100vh - 164px);min-height:270px;touch-action:pan-y}.n{position:absolute;left:4px;z-index:3;pointer-events:none;font-size:12px;font-weight:700;white-space:nowrap;line-height:16px}.n span{margin-right:7px}.n span,.n i{background:var(--b);box-shadow:0 0 0 1px var(--b)}.n i{font-style:normal;color:var(--s);margin-right:6px}#m{color:var(--s);padding:20px 4px}</style>
<div class="b"><select id="u" aria-label="봉 종류"><option value="d">일봉</option><option value="w">주봉</option><option value="m">월봉</option><option value="n">3분</option><option value="q">15분</option><option value="h">60분</option></select><select id="r" aria-label="보는 기간"></select><select id="s" aria-label="몇 초마다 다음 차트로 돌려볼지" hidden><option value="0">▶ 자동</option><option value="3">3초마다</option><option value="5">5초마다</option><option value="10">10초마다</option></select><button id="a" hidden></button><div id="k"><button data-k="b">BB3</button><button data-k="y">음양</button><button data-k="n">신음양</button><button data-k="g">가자</button><button data-k="t">추세</button><button data-k="a">종합</button><button data-k="w">막힘</button><button data-k="e">30EMA</button></div></div>
<div id="t"></div><div id="o"></div><div id="f" hidden></div><div id="w"><div id="c"></div><div class="n" id="n0"></div><div class="n" id="n1"></div><div class="n" id="n2"></div><div class="n" id="n3"></div><div class="n" id="n4"></div></div><div id="z">차트 도구: TradingView Lightweight Charts™</div>
<script src="https://cdn.jsdelivr.net/npm/lightweight-charts@5.0.8/dist/lightweight-charts.standalone.production.js" integrity="sha384-8J8e9bGIwf7e9BLO5rwf4zJwNRKcypGnvuGzORD/t4TrFA1gWbl3Hsi/RvyWwBKl" crossorigin="anonymous"></script>
<script>
const KEY='__KEY__',AVG=__AVG__,DEC=__DEC__,L=window.LightweightCharts,$=i=>document.getElementById(i),P=parent.document,RED='#e5383b',BLUE='#2f7bf6',YANG='#ff3b3b',EUM='#4a78f0',MAC='#f97316',SIG='#a24bd0',GOLD='#d99a1c',BLACK='#111111',PINK='#e83ef0',GREEN='#12c42a';
const fmt=v=>v.toLocaleString('ko-KR',{minimumFractionDigits:DEC,maximumFractionDigits:DEC}),iso=d=>`20${d.slice(0,2)}-${d.slice(2,4)}-${d.slice(4,6)}`;
const TOK='__TOK__';
// 돌려보기: 차트가 다 그려지고 고른 시간(3, 5, 10초)이 지나면 '다음' 단추를 대신 누름. 다음 차트에서도 이어짐
let auto=0,ticking=0,lock=null;const nextB=()=>P.querySelector('[class*="st-key-solo_next"] button');
async function awake(on){try{if(on&&!lock){lock=1;lock=await navigator.wakeLock.request('screen')}else if(!on&&lock&&lock.release){lock.release();lock=null}}catch(x){lock=null}}
function tick(){clearTimeout(ticking);if(auto)ticking=setTimeout(()=>{const b=nextB();if(auto&&b)b.click()},auto*1000)}
function slot(){$('a').hidden=!auto;$('s').hidden=!!auto||!nextB()}
function setAuto(v){auto=v;clearTimeout(ticking);const b=$('a');b.className='on';b.textContent=`■ ${v}초`;b.setAttribute('aria-label','돌려보기 멈춤');$('s').value='0';slot();awake(v);mark();if(v&&bars.length)tick()}
let mode='__MODE__',ups=[],goU=[],goD=[],hit=[],out=[],inA=[],inW=[],outA=[],hopU=[],hopD=[],gold=[],dead=[],cuts=[],unit='d',raw=[],mins=[],quarter=[],bars=[],by={},seen='',chart,S={},range=120,held=120,dark=null,old=0;
const read=c=>{const e=[...P.querySelectorAll('.'+c+KEY)].pop();return e?e.textContent.trim():''};
const parse=t=>t.split(';').filter(Boolean).map(x=>{const [d,o,h,l,c,v]=x.split(',');return {time:d.length>6?Date.UTC(2000+ +d.slice(0,2),d.slice(2,4)-1,+d.slice(4,6),+d.slice(6,8),+d.slice(8,10))/1000:iso(d),open:+o,high:+h,low:+l,close:+c,v:+v}});
const day=()=>'nqh'.includes(unit),group=()=>{if(unit==='n')return mins;if(unit==='q')return quarter;if(unit==='h'){const o=[];let k=-1;for(const b of quarter){const q=Math.floor(b.time/3600);if(q!==k){k=q;o.push({...b,time:q*3600})}else{const a=o[o.length-1];a.high=Math.max(a.high,b.high);a.low=Math.min(a.low,b.low);a.close=b.close;a.v+=b.v}}return o}if(unit==='d')return raw;const out=[];let k='';for(const b of raw){const d=new Date(b.time+'T00:00:00Z'),q=unit==='m'?b.time.slice(0,7):Math.floor((d/864e5+3)/7)+'';
  if(q!==k){k=q;out.push({...b})}else{const a=out[out.length-1];a.high=Math.max(a.high,b.high);a.low=Math.min(a.low,b.low);a.close=b.close;a.v+=b.v}}return out};
const ema=(a,n)=>{const k=2/(n+1);let p=a[0];return a.map((x,i)=>p=i?x*k+p*(1-k):x)};
function calc(){bars=group();by={};const c=bars.map(b=>b.close),e1=ema(c,12),e2=ema(c,26),m=c.map((_,i)=>e1[i]-e2[i]),g=ema(m,9);
  const md=(i,n)=>{if(i<n-1)return null;let h=-1/0,l=1/0;for(let j=i-n+1;j<=i;j++){h=Math.max(h,bars[j].high);l=Math.min(l,bars[j].low)}return (h+l)/2};
  bars.forEach((b,i)=>{b.y=md(i,26);b.s=md(i,52);b.f=b.y;b.e=i>=25?bars[i-25].s:null});
  ups=bars.filter((b,i)=>i&&b.e!=null&&bars[i-1].e!=null&&b.y>b.e&&bars[i-1].y<=bars[i-1].e&&b.close>b.y);
  // 가자: 종가를 12칸 지수평균으로 세 번 다듬은 선. 올라가면 초록, 내려가면 빨강
  const go=ema(ema(ema(c,12),12),12);goU=[];goD=[];let gd=0,gn=0;bars.forEach((b,i)=>{b.go=b.gd=null;if(!i)return;const d=go[i]>go[i-1]?1:go[i]<go[i-1]?-1:gd;if(i<35){gd=d;gn++;return}if(d!==gd){(d>0?goU:goD).push(b);gn=0}gd=d;gn++;b.go=go[i];b.gd=d;b.gn=gn});
  // 추세: 가자와 같은 3중 EMA를 색 없이 한 줄로, 13칸 오른쪽(미래)에 그림. 그래서 아직 오지 않은 13칸까지 선이 나옴
  bars.forEach((b,i)=>{b.tr=i>=48?go[i-13]:null;b.g0=go[i]});
  const tx=go.map((v,i)=>i?(v/go[i-1]-1)*100:0),ts=ema(tx,9);bars.forEach((b,i)=>{const ok=i>=35;b.tx=ok?tx[i]:null;b.ts=ok?ts[i]:null;b.tu=ok&&tx[i]>=tx[i-1]});
  // 초록 화살표: 종가가 볼린저 상한선(18, 2)을 25칸 뒤로 민 선을 위나 아래로 통과
  bars.forEach((b,i)=>{b.u=null;const z=i-25;if(z<17)return;const w=c.slice(z-17,z+1),a=w.reduce((x,y)=>x+y)/18;b.u=a+2*Math.sqrt(w.reduce((x,y)=>x+(y-a)**2,0)/18)});
  const hop=s=>bars.filter((b,i)=>{const p=bars[i-1];return i&&b.u!=null&&p.u!=null&&(s>0?b.close>b.u&&p.close<=p.u:b.close<b.u&&p.close>=p.u)});hopU=hop(1);hopD=hop(-1);
  cuts=bars.filter((b,i)=>i&&(day()?b.time-bars[i-1].time>7200:unit==='d'?b.time.slice(0,7)!==bars[i-1].time.slice(0,7):b.time.slice(0,4)!==bars[i-1].time.slice(0,4))).map(b=>b.time);
  bars.forEach((b,i)=>{const w=c.slice(Math.max(0,i-19),i+1);if(i>=19){const a=w.reduce((x,y)=>x+y)/20,s=Math.sqrt(w.reduce((x,y)=>x+(y-a)**2,0)/20);b.mid=a;b.up=a+3*s;b.lo=a-3*s}if(i>=4)b.m5=w.slice(-5).reduce((x,y)=>x+y)/5;if(i>=33){b.macd=m[i];b.sig=g[i]}by[b.time]=b});
  const hl=(i,n)=>{let h=-1/0,l=1/0;for(let j=i-n+1;j<=i;j++){h=Math.max(h,bars[j].high);l=Math.min(l,bars[j].low)}return [h,l]};let D=null;
  bars.forEach((b,i)=>{b.wr=b.dal=b.ryeo=null;if(i>=13){const [h,l]=hl(i,14);b.wr=h>l?(b.close-h)/(h-l)*100:-50}if(i>=11){const [h,l]=hl(i,12);b.p=b.close-l;b.q=h-l}
    if(i>=15){let x=0,y=0;for(let j=i-4;j<=i;j++){x+=bars[j].p;y+=bars[j].q}b.dal=y>0?x/y*100:50;D=D==null?b.dal:D+(b.dal-D)/3;b.ryeo=D}});
  // 진입 타점: 먼저달려가 과열(-20 위)로 막 들어가고, 주가가 추세선 위이고, 오실레이터가 초록 신호. 팔 자리: 오실레이터가 0 아래로
  hit=bars.filter((b,i)=>i&&b.tr!=null&&b.wr!=null&&bars[i-1].wr!=null&&b.wr>=-20&&bars[i-1].wr<-20&&b.close>b.tr&&b.tx>0&&b.tx>b.ts);out=bars.filter((b,i)=>i&&b.tx!=null&&bars[i-1].tx!=null&&b.tx<=0&&bars[i-1].tx>0);
  // 종합: 신호등이 초록이고 음양도 켜지면(양선이 음선 위) 켜지고, 신호등이 빨강이 되면 꺼짐
  inA=[];inW=[];outA=[];let hA=false,nA=0;bars.forEach((b,i)=>{b.oa=null;b.pw=null;if(i>=20){let z=0;for(let j=i-20;j<i;j++)z+=bars[j].v;if(z>0)b.pw=b.v*20/z}if(b.e==null||b.y==null||b.tx==null)return;if(!hA&&b.tx>0&&b.tx>b.ts&&b.y>b.e){hA=true;nA=0;(b.pw!=null&&b.pw<1||b.close/b.g0-1>.2?inW:inA).push(b)}else if(hA&&b.tx<=0){hA=false;nA=0;outA.push(b)}nA++;b.oa=hA;b.na=nA});
  const e3=ema(c,30);bars.forEach((b,i)=>b.e30=i>=29?e3[i]:null);
  // 막히는 자리: 앞뒤 5칸 가운데 가장 높은(낮은) 봉의 몸통 끝에서 꼬리 끝까지. 그 뒤로 종가가 넘어간 자리는 지우고, 지금 값에서 가장 가까운 위·아래 하나씩만 남김
  walls=[];{const n=bars.length,c0=n?bars[n-1].close:0;let U=null,D=null;for(let i=Math.max(5,n-250);i<n-5;i++){const b=bars[i],w=bars.slice(i-5,i+6),af=bars.slice(i+1);
    if(b.high>=c0&&w.every(x=>x.high<=b.high)&&af.every(x=>x.close<=b.high)){const z={up:1,i,hi:b.high,lo:Math.max(b.open,b.close)};if(!U||z.hi<=U.hi)U=z}
    if(b.low<=c0&&w.every(x=>x.low>=b.low)&&af.every(x=>x.close>=b.low)){const z={up:0,i,lo:b.low,hi:Math.min(b.open,b.close)};if(!D||z.lo>=D.lo)D=z}}
    walls=[U,D].filter(Boolean)}
  const over=(b,i)=>i&&b.macd!=null&&bars[i-1].macd!=null;gold=bars.filter((b,i)=>over(b,i)&&b.macd>b.sig&&bars[i-1].macd<=bars[i-1].sig);dead=bars.filter((b,i)=>over(b,i)&&b.macd<b.sig&&bars[i-1].macd>=bars[i-1].sig)}
const when=t=>{if(typeof t!=='number')return t.replaceAll('-','.');const d=new Date(t*1000).toISOString();return d.slice(2,10).replaceAll('-','.')+' '+d.slice(11,16)};
const RN={n:[[130,'1일'],[390,'3일'],[0,'전체']],q:[[80,'3일'],[132,'5일'],[0,'전체']],h:[[36,'5일'],[72,'10일'],[0,'전체']],d:[[60,'3달'],[120,'6달'],[250,'1년'],[750,'3년'],[0,'전체']]};
const pts=k=>bars.map(b=>b[k]==null?{time:b.time}:{time:b.time,value:b[k]});
// 음선은 25칸 앞까지 그려지므로 아직 오지 않은 날의 자리를 만듦
const ahead=(k='s',m=25,need=52)=>{const o=[],n=bars.length;let t=n?bars[n-1].time:0,step=n>1&&typeof t==='number'?{n:180,q:900,h:3600}[unit]:0;
  for(let i=1;i<=m&&n>=need;i++){if(step)t+=step;else{const d=new Date(t+'T00:00:00Z');if(unit==='m'){d.setUTCDate(1);d.setUTCMonth(d.getUTCMonth()+1)}else if(unit==='w')d.setUTCDate(d.getUTCDate()+7);else do d.setUTCDate(d.getUTCDate()+1);while([0,6].includes(d.getUTCDay()));t=d.toISOString().slice(0,10)}const v=bars[n-1-m+i]?.[k];o.push(v==null?{time:t}:{time:t,value:v})}return o};
// 지금 자리: 음(검정)이 양(분홍) 위면 상승 추세, 두 선 아래면 폭락 주의
const spot=i=>{const b=bars[i];if(!b||b.f==null||b.s==null)return null;if(b.close<Math.min(b.f,b.s))return [BLUE,'두 선 아래 주의'];if(b.f>b.s)return b.close<b.f?[BLUE,'검정선 깨짐']:b.close<=b.f*1.05&&bars.slice(Math.max(0,i-2),i+1).some(x=>x.f!=null&&x.low<=x.f*1.02)?[RED,'눌림목']:[RED,'상승 추세'];return ['var(--s)','기다림']};
const vol=v=>v>=1e8?(v/1e8).toFixed(1)+'억':v>=1e4?(v/1e4).toFixed(1)+'만':Math.round(v)+'';
// 보기를 여러 개 겹칠 수 있게 mode는 켜진 것들의 글자를 이은 것 (예: 'by'는 BB3와 음양)
let wall=1,walls=[],e30=1;const TEAL='#06a0bf';try{wall=localStorage.getItem('wall')==='0'?0:1;e30=localStorage.getItem('e30')==='0'?0:1}catch(x){}
const H=k=>k==='w'?!!wall:k==='e'?!!e30:mode.includes(k),SUB=t=>mode.length===1&&t,LOW=()=>SUB(/[ynta]/.test(mode)),clean=m=>[...'byngta'].filter(k=>String(m||'').includes(k)).join('');let rowsN=1;
// 외국인·기관·개인 순매수 수량. 차트에서 누른 날의 것이고, 아래 작은 글씨는 그날까지 5일을 더한 것
let flows=[],flowText='',calm={},calmText='';const shares=v=>(v>0?'+':v<0?'-':'')+(Math.abs(v)>=1e4?vol(Math.abs(v)):Math.abs(v).toLocaleString('ko-KR'));
function flowBox(b){const e=$('f');if(!flows.length||!b)return;let i=unit==='d'?flows.findIndex(x=>x.d===b.time):flows.length-1;const late=unit==='d'&&b===bars[bars.length-1]&&i<0;if(late)i=flows.length-1;const q=flows[i],d5=q&&i>=4?flows.slice(i-4,i+1):null;
  e.innerHTML=[['외국인',0],['기관',1],['개인',2]].map(([t,k])=>{const v=q?q.v[k]:null;return `<div><span>${t}</span> <b style="color:${v>0?RED:v<0?BLUE:'inherit'}">${v==null?'-':shares(v)}</b><small>${q?(late||unit!=='d'?when(q.d).slice(5)+' · ':'')+(d5?'5일 '+shares(d5.reduce((a,x)=>a+x.v[k],0)):'주'):'최근 30일만'}</small></div>`}).join('')}
function key(){for(const b of $('k').children){const on=H(b.dataset.k);b.classList.toggle('on',on);b.setAttribute('aria-pressed',on)}}
function legend(b){b=b||bars[bars.length-1];if(!b){$('t').textContent=day()?'분봉을 불러오는 중이에요. 몇 초만 기다려 주세요.':'';$('o').innerHTML='';for(let i=0;i<5;i++)$('n'+i).innerHTML='';return}const i=bars.indexOf(b),p=i>0?bars[i-1].close:b.open,r=(b.close/p-1)*100,x=(c,t,v)=>`<span style="color:${c}">${t}${v==null?'':' '+v}</span>`,f=v=>v==null?null:fmt(v),g=v=>v==null?null:v.toFixed(1);
  $('t').innerHTML=`<b>${fmt(b.close)}</b> <span style="color:${r>0?RED:r<0?BLUE:'inherit'};font-weight:700">${r>0?'+':''}${r.toFixed(2)}%</span> ${when(b.time).slice(typeof b.time==='number'?0:2)}`;
  const oc=v=>i>0&&v>p?RED:i>0&&v<p?BLUE:'inherit',pv=b.pw==null||!b.v?'':` · ${b.pw<9.95?b.pw.toFixed(1):Math.round(b.pw)}배`;$('o').innerHTML=[['시가',b.open],['고가',b.high],['저가',b.low]].map(([t,v])=>`<div><span>${t}</span><b style="color:${oc(v)}">${fmt(v)}</b></div>`).join('')+`<div><span>거래량${pv}</span><b>${vol(b.v)}</b></div>`;
  flowBox(b);{const many=mode.length>1,tag=(k,t,h)=>H(k)?[(many&&t?`<i>${t}</i>`:'')+h()]:[];
  const ls=[...tag('b','',()=>x('#1fa971','BB3 하단',f(b.lo))+x('#f59e0b','5선')+x('#94a3b8','20선')),...tag('y','음양',()=>x(YANG,'양',f(b.y))+x(EUM,'음',f(b.e))),...tag('n','신음양',()=>x('var(--i)','음',f(b.f))+x(PINK,'양',f(b.s))+(spot(i)?x(...spot(i)):'')),...tag('g','',()=>(b.go==null?x('var(--s)','가자'):x(b.gd>0?GREEN:RED,'가자',f(b.go))+x(b.gd>0?GREEN:RED,`${b.gd>0?'오름':'내림'} ${b.gn}${{d:'일',w:'주',m:'달'}[unit]||'칸'}째`))),...tag('t','',()=>x(MAC,'추세 12',f(b.tr))+(b.tr==null?'':b.close>b.tr?x(RED,'주가가 선 위'):x(BLUE,'주가가 선 아래'))+(hit.includes(b)?x(GOLD,'▲ 진입 타점'):out.includes(b)?x(BLUE,'▼ 팔 자리'):'')),...tag('a','',()=>(b.oa==null?x('var(--s)','종합: 자료가 모자라요'):x(b.oa?GREEN:'var(--s)',b.oa?'종합 켜짐':'종합 꺼짐',`${b.na}${{d:'일',w:'주',m:'달'}[unit]||'칸'}째`)+x(b.tx<=0?RED:b.tx>b.ts?GREEN:GOLD,'● 신호등')+x(b.y>b.e?GREEN:RED,'● 음양')+(inA.includes(b)?x(GOLD,`▲ 사는 자리${b.pw==null?'':`, 거래량 ${b.pw.toFixed(1)}배`}`):inW.includes(b)?x('#8b93a1','▲ 조심: '+[b.pw!=null&&b.pw<1?`거래량 ${b.pw.toFixed(1)}배 부족`:'',b.close/b.g0-1>.2?`선+${((b.close/b.g0-1)*100).toFixed(0)}% 과열`:''].filter(Boolean).join(', ')):outA.includes(b)?x(BLUE,'▼ 파는 자리'):'')+(k=>unit==='d'&&k!=null?'<br>'+x(k?RED:BLUE,`시장은 120일선 ${k?'위':'아래'}`):'')(calm[b.time]??(b===bars[bars.length-1]?calm.last:null)))),...(e30?[x(TEAL,'30EMA',f(b.e30))+(b.e30==null?'':b.close>=b.e30?x(RED,`주가가 선 위 +${((b.close/b.e30-1)*100).toFixed(1)}%`):x(BLUE,`주가가 선 아래 ${((b.close/b.e30-1)*100).toFixed(1)}%`))]:[])].join('<br>');$('n0').innerHTML=ls;const rn=ls.split('<br>').length;if(rn!==rowsN){rowsN=rn;room()}}
  $('n1').innerHTML=SUB(H('b'))?x(MAC,'MACD',f(b.macd))+x(SIG,'시그널',f(b.sig)):'';$('n4').innerHTML=SUB(H('g'))?(b.tx==null?x('var(--s)','3중 EMA 오실레이터 12'):x(b.tu?GREEN:RED,'오실레이터 12',b.tx.toFixed(2))+x(SIG,'시그널',b.ts.toFixed(2))+(b.tx<=0?x(RED,'● 빨강 신호'):b.tx>b.ts?x(GREEN,'● 초록 신호'):x(GOLD,'● 노랑 신호'))):'';$('n2').innerHTML=LOW()?x(YANG,'먼저달려 14',g(b.wr)):'';$('n3').innerHTML=LOW()?x(YANG,'달',g(b.dal))+x(EUM,'려',g(b.ryeo)):''}
// 칸마다 이름표를 그 칸의 왼쪽 위에 둠
// 글자 줄이 늘면 봉이 글자에 가리지 않게 위를 비움
function room(){if(!chart||!S.k)return;const h=chart.panes()[0].getHeight();if(h>40)S.k.priceScale().applyOptions({scaleMargins:{top:Math.min(.5,Math.max(.14,(rowsN*16+22)/h)),bottom:.1}})}
function place(){room();let y=0;const id=[0,...(SUB(H('b'))?[1]:[]),...(SUB(H('g'))?[4]:[]),...(LOW()?[2,3]:[])];chart.panes().forEach((p,i)=>{$('n'+id[i]).style.top=y+3+'px';y+=p.getHeight()+1})}
function theme(){let e=P.querySelector('.stApp')||P.body,m=getComputedStyle(e).backgroundColor.match(/[\d.]+/g)||[12,14,17],d=(+m[0]+ +m[1]+ +m[2])/3<128;if(d===dark)return;dark=d;
  const z=document.documentElement.style,c=d?['#282d35','#9ba0a9','#c9a866','#f3f1ec','#15171a']:['#dcdcd7','#62676f','#8a6a2c','#15171a','#ffffff'];['--l','--s','--g','--i','--w'].forEach((k,i)=>z.setProperty(k,c[i]));
  document.documentElement.style.colorScheme=d?'dark':'light';document.body.style.background=`rgb(${m.slice(0,3)})`;z.setProperty('--b',`rgba(${m.slice(0,3)},.82)`);
  S.f&&S.f.applyOptions({color:d?'#f3f1ec':BLACK});chart&&chart.applyOptions({layout:{background:{color:`rgb(${m.slice(0,3)})`},textColor:c[1],panes:{separatorColor:c[0],enableResize:false}},grid:{vertLines:{visible:false},horzLines:{color:d?'#232931':'#dfdfda',style:2}},rightPriceScale:{borderColor:c[0]},timeScale:{borderColor:c[0]}})}
function draw(){S.k.setData(bars.map(b=>({time:b.time,open:b.open,high:b.high,low:b.low,close:b.close})));for(const k of ['up','mid','lo','m5'])S[k].setData(H('b')?pts(k):[]);if(S.macd)for(const k of ['macd','sig'])S[k].setData(pts(k));S.y.setData(H('y')?pts('y'):[]);S.e.setData(H('y')?pts('e').concat(ahead()):[]);S.s.setData(H('n')?pts('s'):[]);S.e30.setData(e30?pts('e30'):[]);S.f.setData(H('n')?pts('f'):[]);S.tr.setData(H('t')?pts('tr').concat(ahead('g0',13,49)):[]);S.go.setData(H('g')||H('a')?bars.map(b=>b.go==null?{time:b.time}:{time:b.time,value:b.go,color:!H('g')?(b.oa?GREEN:'#94a3b8'):b.gd>0?GREEN:RED}):[]);if(S.wr){for(const k of ['wr','dal','ryeo'])S[k].setData(pts(k));S.w1.setData(pts('wr'));S.w2.setData(pts('wr'));S.d1.setData(pts('dal'));S.d2.setData(pts('dal'))}key();
  if(S.tx){S.tx.setData(bars.map(b=>b.tx==null?{time:b.time}:{time:b.time,value:b.tx,color:(b.tu?GREEN:RED)+'cc'}));S.ts.setData(pts('ts'))}
  S.h&&S.h.setData(bars.map(b=>b.macd==null?{time:b.time}:{time:b.time,value:b.macd-b.sig,color:(b.macd>=b.sig?RED:BLUE)+'bb'}));legend()}
function show(){const n=bars.length,w=unit==='w'?5:unit==='m'?21:1,k=range>0?Math.max(12,Math.round(range/w)):n;if(!n)return;chart.timeScale().setVisibleLogicalRange({from:n-Math.min(k,n)-.5,to:n+(H('y')&&n>=52?25:H('t')&&n>=49?13:1)})}
function mark(){const l=RN[unit]||RN.d;$('r').innerHTML=(range<0?'<option value="-1">직접</option>':'')+l.map(([v,t])=>`<option value="${v}">${t}</option>`).join('');$('u').value=unit;$('r').value=range;if(TOK)try{if(range>=0)held=range;sessionStorage.setItem('solo',JSON.stringify([TOK,mode,unit,held,auto]))}catch(x){}}
function pull(){theme();const ct=read('ck');if(ct!==calmText){calmText=ct;calm={};for(const x of ct.split(';'))if(x)calm.last=calm[iso(x.slice(0,6))]=x[6]==='1';legend()}const ft=read('cf');if(ft!==flowText){flowText=ft;flows=ft.split(';').filter(Boolean).map(x=>{const [d,...v]=x.split(',');return {d:iso(d),v:v.map(Number)}});$('f').hidden=!flows.length;document.body.classList.toggle('fl',!!flows.length);flowBox(bars[bars.length-1]);for(const t of [60,400])setTimeout(()=>{try{place()}catch(x){}},t)}const h=read('ch'),n=read('cn'),q=read('cm'),z=read('cq'),x=h.length+'|'+q+'|'+z+'|'+n;if(!n||x===seen)return;const first=!seen;seen=x;const m=new Map();for(const b of parse(h))m.set(b.time,b);for(const b of parse(n))m.set(b.time,b);
  const v=first||!bars.length?null:chart.timeScale().getVisibleLogicalRange(),was=bars.length,head=was?bars[0].time:0;raw=[...m.values()].sort((a,b)=>a.time<b.time?-1:1);mins=parse(q);quarter=parse(z);calc();draw();
  if(first&&auto)tick();if(!v||range===0)show();else{const pre=Math.max(0,bars.findIndex(b=>b.time>=head)),d=v.to>=was-1?bars.length-was:pre;if(d)chart.timeScale().setVisibleLogicalRange({from:v.from+d,to:v.to+d})}}
if(!L)$('c').innerHTML='<p id="m">차트를 불러오지 못했어요. 인터넷을 확인하고 종목을 다시 눌러 주세요.</p>';
else{
// 음양과 신음양에서는 MACD 칸을 빼므로 보기를 바꾸면 차트를 새로 만듦
function build(){if(chart)chart.remove();S={};let pn=0;const B=SUB(H('b')),T=SUB(H('g')),Y=LOW(),pB=B?++pn:0,pT=T?++pn:0,pY=Y?++pn:0;if(Y)pn++;chart=L.createChart($('c'),{autoSize:true,layout:{fontSize:11,attributionLogo:false,panes:{enableResize:false}},handleScroll:{horzTouchDrag:true,vertTouchDrag:false,mouseWheel:true,pressedMouseMove:true},handleScale:{pinch:true,mouseWheel:true,axisPressedMouseMove:{time:true,price:false}},
  timeScale:{rightOffset:1,minBarSpacing:.3,secondsVisible:false,fixLeftEdge:true,tickMarkFormatter:(t,k)=>{if(typeof t==='number'){const d=new Date(t*1000).toISOString();return k<3?`${+d.slice(5,7)}/${+d.slice(8,10)}`:d.slice(11,16)}const [y,m,d]=(typeof t==='string'?t:`${t.year}-${t.month}-${t.day}`).split('-');return k===0?y+'':k===1?`${+m}월`:`${+m}/${+d}`}},localization:{locale:'ko-KR',timeFormatter:t=>when(typeof t==='object'?`${t.year}-${String(t.month).padStart(2,0)}-${String(t.day).padStart(2,0)}`:t)},crosshair:{mode:0}});
  const pf={type:'custom',minMove:DEC?.01:1,formatter:fmt},q={priceLineVisible:false,lastValueVisible:false,crosshairMarkerVisible:false,priceFormat:pf},ln=(c,w,p=0,o={})=>chart.addSeries(L.LineSeries,{...q,color:c,lineWidth:w,...o},p);
  S.up=ln('#94a3b8',1,0,{lineStyle:2});S.mid=ln('#94a3b8',1);S.lo=ln('#1fa971',1.5);S.m5=ln('#f59e0b',1);
  S.e=ln(EUM,1.5);S.y=ln(YANG,1.5);S.s=ln(PINK,2);S.f=ln(BLACK,2);S.go=ln(GREEN,3);S.tr=ln(MAC,2.5);S.e30=ln(TEAL,2,0,{autoscaleInfoProvider:()=>null});
  S.k=chart.addSeries(L.CandlestickSeries,{upColor:RED,borderUpColor:RED,wickUpColor:RED,downColor:BLUE,borderDownColor:BLUE,wickDownColor:BLUE,priceFormat:pf},0);
  // 여러 개를 겹치거나 종합·가자·추세만 볼 때, 멀리 있는 선 때문에 봉이 눌리므로, 봉(과 BB3 하단)에 맞춰 확대함. 그 밖의 선은 화면 밖으로 나갈 수 있음
  if(mode.length>1||/[agt]/.test(mode)){for(const k of ['up','mid','m5','e','y','s','f','go','tr'])S[k].applyOptions({autoscaleInfoProvider:()=>null});S.k.applyOptions({autoscaleInfoProvider:o=>{const r=o();if(r&&r.priceRange){const d=(r.priceRange.maxValue-r.priceRange.minValue)*.06;r.priceRange={minValue:r.priceRange.minValue-d,maxValue:r.priceRange.maxValue+d}}return r}})}
  if(AVG)S.k.createPriceLine({price:AVG,color:'#a855f7',lineWidth:2,lineStyle:2,axisLabelVisible:true,title:'내 평균'});
  if(B){S.h=chart.addSeries(L.HistogramSeries,{...q,lastValueVisible:true},pB);S.macd=ln(MAC,1,pB);S.sig=ln(SIG,1,pB);S.macd.priceScale().applyOptions({scaleMargins:{top:.24,bottom:.12}})}
  // 과열은 살구색, 침체는 하늘색으로 채움
  const NO='rgba(0,0,0,0)',box=(p,lo,hi,a,z)=>{const pct={type:'custom',minMove:.01,formatter:v=>v.toFixed(1)},o={priceFormat:pct,autoscaleInfoProvider:()=>({priceRange:{minValue:lo-4,maxValue:hi+4}})},
    f=(base,top)=>chart.addSeries(L.BaselineSeries,{...q,...o,baseValue:{type:'price',price:base},topLineColor:NO,bottomLineColor:NO,topFillColor1:top?'rgba(240,150,90,.6)':NO,topFillColor2:top?'rgba(240,150,90,.45)':NO,bottomFillColor1:top?NO:'rgba(90,190,235,.45)',bottomFillColor2:top?NO:'rgba(90,190,235,.6)'},p),r=[f(a,true),f(z,false),ln(YANG,1,p,{...o,lastValueVisible:true})];
    for(const v of [a,z])r[2].createPriceLine({price:v,color:EUM,lineWidth:1,lineStyle:0,axisLabelVisible:false,title:''});return r};
  if(T){const o={priceFormat:{type:'custom',minMove:.01,formatter:v=>v.toFixed(2)}};S.tx=chart.addSeries(L.HistogramSeries,{...q,...o,lastValueVisible:true},pT);S.ts=ln(SIG,1.5,pT,o);S.tx.createPriceLine({price:0,color:'#94a3b8',lineWidth:1,lineStyle:0,axisLabelVisible:false,title:''});S.tx.priceScale().applyOptions({scaleMargins:{top:.2,bottom:.08}})}
  if(Y){[S.w1,S.w2,S.wr]=box(pY,-100,0,-20,-80);[S.d1,S.d2,S.dal]=box(pY+1,0,100,80,20);S.ryeo=ln(EUM,1,pY+1)}
  let wallY={};
  const wallP={paneViews:()=>['bottom','top'].map(at=>({zOrder:()=>at,renderer:()=>({draw:t=>t.useMediaCoordinateSpace(z=>{if(at==='top')wallY={};if(!wall)return;const c=z.context,W=z.mediaSize.width,Ht=z.mediaSize.height;c.save();c.font='600 11px sans-serif';
    for(const q of walls){const b=bars[q.i];if(!b)continue;let x=chart.timeScale().timeToCoordinate(b.time),a=S.k.priceToCoordinate(q.hi),d=S.k.priceToCoordinate(q.lo);if(x===null||a===null||d===null||x>W)continue;x=Math.max(0,x);if(d-a<5){const m=(a+d)/2;a=m-2.5;d=m+2.5}if(d<0||a>Ht)continue;
      const k=q.up?(dark?'245,155,80':'200,95,15'):(dark?'60,190,170':'15,130,115');if(at==='bottom'){c.fillStyle=`rgba(${k},.2)`;c.fillRect(x,a,W-x,d-a);continue}
      const s=`${q.up?'위로 막힘':'아래 받침'} ${q.lo===q.hi?fmt(q.hi):fmt(q.lo)+'~'+fmt(q.hi)}`,w=c.measureText(s).width,X=W-w-4;let y=q.up?a-5:d+13;if(q.up&&y<rowsN*16+16||!q.up&&y>Ht-3)y=(a+d)/2+4;
      c.fillStyle=dark?'rgba(12,14,17,.8)':'rgba(255,255,255,.8)';c.fillRect(X-2,y-10,w+4,13);c.fillStyle=`rgb(${k})`;c.fillText(s,X,y);wallY[q.up]=[X,y]}c.restore()})})}))};
  S.k.attachPrimitive(wallP);
  // 화면에 보이는 동안의 최고·최저가
  const peak={paneViews:()=>[{zOrder:()=>'top',renderer:()=>({draw:t=>t.useMediaCoordinateSpace(z=>{const v=chart.timeScale().getVisibleLogicalRange(),c=z.context,n=bars.length;if(!v||!n)return;let a=null,l=null;
    for(let i=Math.max(0,Math.ceil(v.from));i<=Math.min(n-1,Math.floor(v.to));i++){const b=bars[i];if(!a||b.high>a.high)a=b;if(!l||b.low<l.low)l=b}if(!a||a===l)return;const now=bars[n-1].close;c.save();c.font='600 11px sans-serif';
    for(const [b,p,name,col,dy] of [[a,a.high,'최고',RED,-5],[l,l.low,'최저',BLUE,27]]){const x=chart.timeScale().timeToCoordinate(b.time),y=S.k.priceToCoordinate(p);if(x===null||y===null)continue;const m=when(b.time).split(' ')[0].split('.').slice(1).map(Number).join('/'),s=`${name} ${fmt(p)} (${now>=p?'+':''}${((now/p-1)*100).toFixed(1)}%, ${m})`,w=c.measureText(s).width;c.fillStyle=col;c.fillText(s,Math.max(2,Math.min(x-w/2,z.mediaSize.width-w-2)),(t=>{const q=wallY[dy<0?1:0],L0=Math.max(2,Math.min(x-w/2,z.mediaSize.width-w-2));if(!q||L0+w<q[0]-4||Math.abs(t-q[1])>=12)return t;const g=dy<0?q[1]-13:q[1]+12;return g<rowsN*16+12||g>z.mediaSize.height-1?(dy<0?q[1]+13:q[1]-12):g})(Math.max(rowsN*16+18,Math.min(y+dy,z.mediaSize.height-3))))}c.restore()})})}]};
  S.k.attachPrimitive(peak);
  // 화살표. 차트 도구의 화살표는 칸을 납작하게 만들어서 직접 그림. z는 크기, up이 거짓이면 아래로
  const arrows=(ser,list)=>({paneViews:()=>[{zOrder:()=>'top',renderer:()=>({draw:t=>t.useMediaCoordinateSpace(q=>{const c=q.context,ts=chart.timeScale(),used={};c.save();
    for(const [bs,col,z,up,at] of list())for(const b of bs){const x=ts.timeToCoordinate(b.time);if(x===null||x<-9||x>q.mediaSize.width+9)continue;const y0=ser.priceToCoordinate(at(b));if(y0===null)continue;
      const uk=b.time+(up?'u':'d'),off=used[uk]||0;used[uk]=off+z*2+2;const h=up?1:-1,y=up?Math.min(y0+4+off,q.mediaSize.height-z*2.2):Math.max(y0-4-off,z*2.2);c.fillStyle=col;c.beginPath();c.moveTo(x,y);c.lineTo(x+z,y+h*z);c.lineTo(x+z*.45,y+h*z);c.lineTo(x+z*.45,y+h*z*2);c.lineTo(x-z*.45,y+h*z*2);c.lineTo(x-z*.45,y+h*z);c.lineTo(x-z,y+h*z);c.closePath();c.fill()}c.restore()})})}]});
  S.k.attachPrimitive(arrows(S.k,()=>[...(H('a')?[[inA,GOLD,6.5,true,b=>b.low],[inW,'#8b93a1',5,true,b=>b.low],[outA,BLUE,5.5,false,b=>b.high]]:[]),...(H('t')?[[hit,GOLD,6.5,true,b=>b.low],[out,BLUE,5.5,false,b=>b.high]]:[]),...(H('g')?[[goU,GREEN,5.5,true,b=>b.low],[goD,RED,5.5,false,b=>b.high]]:[]),...(H('y')?[[ups,GOLD,6,true,b=>b.low]]:[]),...(H('b')||H('n')?[[gold,RED,4.5,true,b=>b.low]]:[]),...(H('n')?[[hopU,GREEN,4.5,true,b=>b.low],[hopD,GREEN,4.5,false,b=>b.high]]:[])]));
  if(B)S.macd.attachPrimitive(arrows(S.macd,()=>[[gold,RED,3,true,b=>Math.min(b.macd,b.sig)],[dead,BLUE,3,false,b=>Math.max(b.macd,b.sig)]]));
  // 날(일봉은 달, 주봉과 월봉은 해)이 바뀌는 곳에 세로선. 너무 촘촘해지면 건너뜀
  const split={paneViews:()=>[{zOrder:()=>'bottom',renderer:()=>({draw:t=>t.useBitmapCoordinateSpace(z=>{const g=z.context,ts=chart.timeScale(),half=ts.options().barSpacing/2;let last=-99;g.save();g.setLineDash([4*z.horizontalPixelRatio,4*z.horizontalPixelRatio]);g.strokeStyle=dark?'#3a414b':'#cfd1d4';g.lineWidth=Math.max(1,Math.floor(z.horizontalPixelRatio));
    for(const c of cuts){const x=ts.timeToCoordinate(c);if(x===null||x-half-last<26)continue;last=x-half;if(last<0)continue;const p=Math.round(last*z.horizontalPixelRatio)+.5;g.beginPath();g.moveTo(p,0);g.lineTo(p,z.bitmapSize.height);g.stroke()}g.restore()})})}]};
  chart.panes().forEach((p,i)=>{p.setStretchFactor(i===0?5:pn>2?1.45:i===pT?2.4:1.9);p.attachPrimitive(split)});
  setTimeout(place,60);setTimeout(place,400);
  chart.subscribeCrosshairMove(e=>legend(e.time&&by[typeof e.time==='object'?`${e.time.year}-${String(e.time.month).padStart(2,0)}-${String(e.time.day).padStart(2,0)}`:e.time]));
  dark=null;theme();chart.applyOptions({timeScale:{timeVisible:day()}})}
  if(!mode)try{mode=localStorage.getItem('mode2')||'y'}catch(x){mode='y'}
  if(TOK)try{const h=JSON.parse(sessionStorage.getItem('solo')||'[]');if(h[0]===TOK){mode=clean(h[1])||mode;unit=h[2];range=held=h[3];auto=+h[4]||0}}catch(x){}
  mode=clean(mode)||'b';build();new ResizeObserver(place).observe($('c'));$('c').addEventListener('pointermove',()=>requestAnimationFrame(place));
  $('u').onchange=e=>{const b=e.target.value;if(b&&b!==unit){const o=day();unit=b;if(day())range={n:130,q:132,h:0}[b];else if(o)range=b==='d'?120:750;else if(b!=='d'&&(range<=120&&range!==0))range=750;else if(range<0)range=120;chart.applyOptions({timeScale:{timeVisible:day()}});calc();draw();show();mark()}};
  $('k').onclick=e=>{const m=e.target.dataset.k;if(m==='w'){wall=wall?0:1;try{localStorage.setItem('wall',wall)}catch(x){}key();S.k.applyOptions({});return}if(m==='e'){e30=e30?0:1;try{localStorage.setItem('e30',e30)}catch(x){}S.e30.setData(e30?pts('e30'):[]);key();legend();return}const next=m&&clean(H(m)?mode.replace(m,''):mode+m);if(next){mode=next;try{localStorage.setItem('mode2',mode)}catch(x){}const keep=range<0?chart.timeScale().getVisibleLogicalRange():null;build();draw();if(keep)chart.timeScale().setVisibleLogicalRange(keep);else show();mark()}};
  $('r').onchange=e=>{range=+e.target.value;if(range>=0)show();mark()};
  $('c').addEventListener('pointerdown',()=>{if(range!==-1){range=-1;mark()}});$('c').addEventListener('wheel',()=>{if(range!==-1){range=-1;mark()}},{passive:true});
  $('a').onclick=()=>setAuto(0);$('s').onchange=e=>setAuto(+e.target.value);$('c').addEventListener('pointerdown',()=>{if(auto)setAuto(0)});setAuto(auto);addEventListener('pagehide',()=>awake(false));setTimeout(()=>{slot();if(auto&&!bars.length)tick()},4000);
  key();mark();pull();setInterval(pull,700)}
</script>
"""

def solo_open(row, where, rows=()):
    """종목 하나만 따로 보는 화면을 엶. rows는 누른 목록 전체로, '다음'을 누를 때 차례로 씀"""
    items, seen, at = [], set(), 0
    for x in rows or [row]:
        if not x["code"] or x["code"] in seen:
            continue  # 여러 계좌에 있는 같은 종목은 한 번만
        if x["code"] == row["code"]:
            x, at = row, len(items)
        seen.add(x["code"])
        items.append({"code": x["code"], "name": re.sub(r"^\d+\. ", "", str(x["name"])), "avg": float(x.get("avg") or 0), "qty": float(x.get("qty") or 0),
                      "p": None if x.get("none") or not x.get("price") else {"price": x["price"], "pct": x["pct"]}})
    st.session_state["solo"] = {"where": where, "items": items, "at": at, "id": f"{time.time():.3f}"}
    st.rerun()

def solo_next():
    solo = st.session_state["solo"]
    solo["at"] = (solo["at"] + 1) % len(solo["items"])

@st.fragment(run_every=5)
def solo_head(x):
    """맨 위의 이름과 지금 시세"""
    usd = ":" in x["code"]
    if x["p"]:  # 목록에 있던 시세를 먼저 보여주고 새 시세는 뒤에서 받음. 차트가 기다리지 않게
        threading.Thread(target=live_prices, args=((x["code"],), "solo"), daemon=True).start()
        p, at = price_box("solo")["data"].get(x["code"], (None, 0))
        p = p if p and time.time() - at < 90 else x["p"]
    else:
        p = (live_prices((x["code"],), "solo") or {}).get(x["code"], (None, 0))[0]
    price = "…" if not p else f"${p['price']:,.2f}" if usd else f"{p['price']:,.0f}"
    mine = ""
    if x["qty"] and x["avg"]:
        mine = f"{x['qty']:,.4f}".rstrip("0").rstrip(".") + "주, 평균 " + (f"${x['avg']:,.2f}" if usd else f"{x['avg']:,.0f}원")
        if p:
            g, rate = (p["price"] - x["avg"]) * x["qty"], (p["price"] / x["avg"] - 1) * 100
            mine += f" <b style='color:{color(g)}'>" + (f"{'-' if g < 0 else '+'}${abs(g):,.2f}" if usd else f"{g:+,.0f}원") + f" ({rate:+.1f}%)</b>"
    st.markdown(f"<div style='display:flex;justify-content:space-between;align-items:center;gap:10px;height:52px;margin-bottom:14px'>"
                f"<div style='min-width:0'><div style='font-size:19px;font-weight:700;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;line-height:1.35'>{html.escape(x['name'])}</div>"
                f"<div style='font-size:12.5px;opacity:.85;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;line-height:1.4'>{mine or html.escape(x['code'].split(':')[-1])}</div></div>"
                f"<div style='text-align:right;white-space:nowrap;color:{color(p['pct'] if p else 0)};font-weight:700'><div style='font-size:22px;line-height:1.25'>{price}</div>"
                f"<div style='font-size:14px;line-height:1.3'>{(('▲ ' if p['pct'] > 0 else '▼ ' if p['pct'] < 0 else '') + format(abs(p['pct']), '.2f') + '%') if p else ''}</div></div></div>", unsafe_allow_html=True)

@st.fragment
def solo_view():
    solo = st.session_state.get("solo")
    if not solo:
        return
    items, at = solo["items"], solo["at"]
    x = items[at]
    with keyed(f"solo_page_{at}"):
        with keyed(f"solo_back_{at}"):
            if st.button("‹ 뒤로", key=f"solo_back_go_{at}"):
                st.session_state["solo"] = None
                st.rerun()
        if len(items) > 1:
            with keyed(f"solo_next_{at}"):
                st.button(f"다음 › {at + 1}/{len(items)}", key=f"solo_next_go_{at}", on_click=solo_next)
        solo_head(x)
        watch_star(x)
        draw_chart(x, solo["where"], solo["id"])
    if len(items) > 1:  # 다음 차트를 미리 받아 둠
        code = items[(at + 1) % len(items)]["code"]
        threading.Thread(target=lambda: (chart_data(code), past_days(code)), daemon=True).start()

def trade_amount(x):
    """거래대금. 미국 종목은 달러로"""
    if ":" not in x["code"]:
        return won_amount(x["amount"])
    v = x["amount"]
    return f"{v / 1e8:,.1f}억 달러" if v >= 1e8 else f"{v / 1e4:,.0f}만 달러"

def won_amount(v):
    return f"{v / 1e12:,.2f}조" if v >= 1e12 else f"{v / 1e8:,.0f}억"

FLOW_WHO = {"둘 다": ("frgn", "orgn"), "외국인": ("frgn",), "기관": ("orgn",)}

def flow_sum(days, n):
    """최근 n거래일의 수급: 순매수 금액(원, 그날 종가로 계산), 거래량에서 차지한 비중(%), 연속으로 사거나 판 날(팔면 음수), 그동안의 등락률"""
    part, out = days[:n], {}
    vol = sum(d["vol"] for d in part)
    for k in ("frgn", "orgn", "prsn"):
        out[k] = sum(d[k] * d["close"] for d in part)
        out[k + "_p"] = sum(d[k] for d in part) / vol * 100 if vol else 0
        sign = (days[0][k] > 0) - (days[0][k] < 0) if days else 0
        run = 0
        for d in days:
            if not sign or d[k] * sign <= 0:
                break
            run += 1
        out[k + "_run"] = run * sign
    out["move"] = (days[0]["close"] / days[n]["close"] - 1) * 100 if len(days) > n else None
    return out

def flow_won(v):
    """+123억, -4,500만"""
    sign = "+" if v > 0 else "-" if v < 0 else ""
    v = abs(v)
    return sign + (f"{v / 1e12:,.2f}조" if v >= 1e12 else f"{v / 1e8:,.0f}억" if v >= 1e9 else f"{v / 1e8:,.1f}억" if v >= 1e8 else f"{v / 1e4:,.0f}만" if v >= 1e4 else "0")

def run_text(v):
    return f"{abs(v)}일째 {'사는' if v > 0 else '파는'} 중" if abs(v) > 1 else ""

@st.cache_data(ttl=600, show_spinner=False)
def flow_days(code):
    client = get_kis_client()
    days = client.get_flow(code) if client.authenticate() else None
    if not days:
        raise ValueError("no flow")  # 못 받은 것은 기억하지 않음
    return days

def flow_line(code, key=""):
    """차트 아래의 업종, 테마, 수급 표"""
    if ":" in code:
        return
    sector, themes = sector_info(code)
    if sector or themes:
        st.markdown(sector_tag(code) + f"<span style='font-size:13px;opacity:.75'>{html.escape(', '.join(themes[:6]))}</span>", unsafe_allow_html=True)
    try:
        days = flow_days(code)
    except Exception:
        return
    # 차트 위의 외국인·기관·개인 칸이 읽어 갈 순매수 수량(주)
    st.markdown(f"<span class='cf{key}' style='display:none'>{';'.join(f'{d["date"][2:]},{d["frgn"]:.0f},{d["orgn"]:.0f},{d["prsn"]:.0f}' for d in reversed(days))}</span><i class='solo_hide'></i>", unsafe_allow_html=True)
    cell = lambda v: f"<td style='text-align:right;padding:3px 0;font-weight:600;color:{color(v)}'>{flow_won(v)}</td>"
    sums = {n: flow_sum(days, n) for n in (1, 5, 20)}
    rows = "".join(f"<tr><td style='padding:3px 0'>{t} <span style='font-size:12px;opacity:.7'>{run_text(sums[1][k + '_run'])}</span></td>" + "".join(cell(sums[n][k]) for n in sums) + "</tr>"
                   for k, t in (("frgn", "외국인"), ("orgn", "기관"), ("prsn", "개인")))
    d = days[0]["date"]
    st.markdown(f"<table style='width:100%;border-collapse:collapse;font-size:14px;margin:0 0 8px'><tr style='font-size:12px;opacity:.7'><td>수급 (순매수)</td><td style='text-align:right'>{int(d[4:6])}/{int(d[6:])}</td>"
                f"<td style='text-align:right'>5일</td><td style='text-align:right'>20일</td></tr>{rows}</table>", unsafe_allow_html=True)

@st.fragment
def flow_tab():
    count = st.slider("조사 종목 수 (거래대금 순)", 50, 300, 150, 50, key="flow_n")
    st.caption(f"외국인과 기관이 사 모으는 종목을 찾아요. 거래대금 상위 {count}종목에, 오늘 외국인과 기관이 많이 사고판 종목을 더해서 조사해요. {max(1, round((count + 80) * 0.16 / 60))}분쯤 걸려요. 끝날 때까지 화면을 닫지 마세요.")
    if st.button("찾기", key="flow_go", type="primary"):
        client = ready_client()
        if client:
            bar = st.progress(0.0, "종목을 고르는 중...")
            top = {x["code"]: x for x in client.by_amount(lambda v: bar.progress(min(v, 1.0) * 0.1, "거래대금 상위 종목을 고르는 중..."))[:count]}
            for sell in (False, True):
                for c, x in client.flow_top(sell).items():
                    top.setdefault(c, x)
            rows, fail = [], 0
            for i, x in enumerate(top.values()):
                bar.progress(0.1 + 0.9 * (i + 1) / len(top), f"{x['name']} ({i + 1}/{len(top)})")
                days = client.get_flow(x["code"])
                if days:
                    if not sector_info(x["code"])[0]:
                        client.get_price(x["code"])  # 업종 파일에 없으면 시세와 함께 오는 업종을 씀
                    rows.append({**x, "days": days})
                else:
                    fail += 1
                    if client.token is None and not client.authenticate():
                        break
            bar.empty()
            if not rows:
                nothing(client)
            else:
                st.session_state["flow"] = {"rows": rows, "fail": fail, "time": f"{dt.now(KST):%m월 %d일 %H:%M}"}
    got = st.session_state.get("flow")
    if not got:
        return
    c1, c2 = st.columns(2)
    who = c1.pills("누가", list(FLOW_WHO), default="둘 다", key="flow_who", label_visibility="collapsed") or "둘 다"
    side = c2.pills("방향", ["사는 종목", "파는 종목"], default="사는 종목", key="flow_side", label_visibility="collapsed") or "사는 종목"
    span = st.pills("기간", ["오늘", "3일", "5일", "10일", "20일"], default="5일", key="flow_span", label_visibility="collapsed", format_func=lambda v: "하루" if v == "오늘" else v) or "5일"
    n, keys, sign = 1 if span == "오늘" else int(span[:-1]), FLOW_WHO[who], 1 if side == "사는 종목" else -1
    rows = []
    for x in got["rows"]:
        if len(x["days"]) >= n:
            rows.append({**x, **flow_sum(x["days"], n), "sector": sector_info(x["code"])[0] or "업종 미확인", "themes": sector_info(x["code"])[1]})
    last = max(x["days"][0]["date"] for x in got["rows"])
    st.markdown(f"**{len(rows)}종목을 조사했어요** ({got['time']}, {int(last[4:6])}/{int(last[6:])} 장 마감까지의 수급)" + (f", 못 받은 {got['fail']}종목은 뺐어요" if got["fail"] else ""))
    total = {k: sum(x[k] for x in rows) for k in ("frgn", "orgn")}
    st.markdown(f"<div style='font-size:14px'>조사한 종목을 모두 더하면 외국인 <b style='color:{color(total['frgn'])}'>{flow_won(total['frgn'])}</b>, 기관 <b style='color:{color(total['orgn'])}'>{flow_won(total['orgn'])}</b></div>", unsafe_allow_html=True)
    # 섹터별로 더해서 돈이 들어온 곳과 나간 곳
    sums = {}
    for x in rows:
        sums.setdefault(x["sector"], []).append(sum(x[k] for k in keys))
    rank = sorted(((t, sum(v), len(v)) for t, v in sums.items()), key=lambda v: (v[0] == "업종 미확인", -v[1] * sign))
    big = max((abs(v) for _, v, _ in rank), default=0) or 1
    st.markdown(f"##### 섹터별 {'외국인+기관' if who == '둘 다' else who} 순매수 ({'하루' if n == 1 else span})")
    st.markdown("".join(f"<div style='display:flex;align-items:center;gap:8px;font-size:14px;padding:3px 0'><span style='width:38%;white-space:nowrap;overflow:hidden;text-overflow:ellipsis'>{html.escape(t)} <span style='font-size:12px;opacity:.6'>{c}</span></span>"
                        f"<span style='flex:1;height:8px;border-radius:4px;background:#94a3b822'><span style='display:block;height:8px;border-radius:4px;width:{abs(v) / big * 100:.0f}%;background:{color(v)}'></span></span>"
                        f"<b style='width:72px;text-align:right;white-space:nowrap;color:{color(v)}'>{flow_won(v)}</b></div>" for t, v, c in rank[:8]), unsafe_allow_html=True)
    calm = st.toggle("덜 오른 종목만 (그 기간 등락이 +5% 이하)", key="flow_calm") if sign > 0 else False
    fit = [x for x in rows if all(x[k] * sign > 0 for k in keys) and (not calm or (x["move"] is not None and x["move"] <= 5))]
    themes = {}
    for x in fit:
        for t in x["themes"]:
            themes.setdefault(t, []).append(x["code"])
    hot = sorted((t for t in themes if len(themes[t]) > 1), key=lambda t: -len(themes[t]))[:15]
    names = [f"섹터 · {t}" for t, _, _ in rank if any(x["sector"] == t for x in fit)] + [f"테마 · {t} ({len(themes[t])})" for t in hot]
    if st.session_state.get("flow_pick") not in [None, "전체"] + names:
        st.session_state["flow_pick"] = "전체"
    pick = st.selectbox("섹터나 테마로 골라 보기", ["전체"] + names, key="flow_pick")
    if pick.startswith("섹터 · "):
        fit = [x for x in fit if x["sector"] == pick[5:]]
    elif pick.startswith("테마 · "):
        fit = [x for x in fit if x["code"] in themes[pick[5:pick.rindex(" (")]]]
    run = lambda x: min(max(x[k + "_run"] * sign, 0) for k in keys)
    for x in fit:
        # 같은 테마가 여럿 잡힌 것부터 두 개만
        x["theme"] = ", ".join(sorted(x["themes"], key=lambda t: -len(themes.get(t, [])))[:2])
        x["sub"] = " · ".join(f"{t} {flow_won(x[k])}" + (f" {abs(x[k + '_run'])}일째" if x[k + "_run"] * sign > 1 else "") for k, t in (("frgn", "외국인"), ("orgn", "기관")))
        x["sub2"] = f"거래량의 {sum(x[k + '_p'] for k in keys):+.1f}%" + (f", 그동안 주가 {x['move']:+.1f}%" if x["move"] is not None else "") + (f" · {x['theme']}" if x["theme"] else "")
        x["frgn_won"], x["orgn_won"], x["run"] = round(x["frgn"]), round(x["orgn"]), run(x)
    order = st.pills("순서", ["금액 큰 순", "비중 큰 순", "오래 산 순"], default="금액 큰 순", key="flow_order", label_visibility="collapsed", format_func=lambda v: "연속일 긴 순" if v == "오래 산 순" else v) or "금액 큰 순"
    fit.sort(key={"금액 큰 순": lambda x: -sum(x[k] for k in keys) * sign, "비중 큰 순": lambda x: -sum(x[k + "_p"] for k in keys) * sign,
                  "오래 산 순": lambda x: (-run(x), -sum(x[k] for k in keys) * sign)}[order])
    st.markdown(f"##### {'외국인과 기관이 함께' if who == '둘 다' else who + '이'} {'산' if sign > 0 else '판'} 종목: {len(fit)}개")
    result_cards("flow", fit, 40)
    st.caption("금액은 순매수 수량에 그날 종가를 곱한 어림값이에요. 오늘 수급은 장이 끝난 뒤에 나와요. 외국인과 기관이 샀다고 꼭 오르는 것은 아니니, 종목을 눌러 차트 자리를 함께 보세요.")
    if fit:
        csv_button("수급", fit, BASE_COLS + [("sector", "섹터"), ("theme", "테마"), ("frgn_won", "외국인 순매수(원)"), ("orgn_won", "기관 순매수(원)"), ("run", "연속일"), ("move", "기간 등락률(%)")])

def result_cards(where, rows, limit=60, line=None):
    """결과 목록. 누르면 차트가 펼쳐짐"""
    for x in rows[:limit]:
        price = "…" if x.get("none") else f"${x['price']:,.2f}" if ":" in x["code"] else f"{x['price']:,.0f}원"
        with keyed(f"card_{where}_{x['code']}"):
            st.markdown(f"<div style='display:flex;justify-content:space-between;gap:8px;padding:10px 2px'>"
                        f"<div style='min-width:0'><div style='font-size:17px;font-weight:700'>{html.escape(x['name'])} <span style='font-size:13px;opacity:.6'>차트 ›</span></div>"
                        f"<div style='font-size:13px;opacity:.85'>{'' if where.startswith(('watch', 'uwatch')) else sector_tag(x['code'])}{html.escape(x['sub'])}</div>"
                        + (f"<div style='font-size:12.5px;opacity:.65'>{html.escape(x['sub2'])}</div>" if x.get("sub2") else "") + f"</div>"
                        f"<div style='text-align:right;white-space:nowrap'><div style='font-size:17px;font-weight:700'>{price}</div>"
                        f"<div style='font-size:14px;font-weight:600;color:{color(x['pct'])}'>{'' if x.get('none') else f"{x['pct']:+.2f}%"}</div></div></div>", unsafe_allow_html=True)
            if st.button(f"{x['name']} 차트", key=f"pick_{where}_{x['code']}"):
                solo_open(x, where, line or rows[:limit])
    if len(rows) > limit:
        st.caption(f"위에서부터 {limit}종목만 보여요. 나머지 {len(rows) - limit}종목은 CSV에 있어요.")

def keyed(key):
    try:
        return st.container(key=key)
    except TypeError:  # 옛날 Streamlit
        return st.container()

def csv_button(where, rows, cols):
    data = pd.DataFrame([{t: x.get(k) for k, t in cols} for x in rows]).to_csv(index=False).encode("utf-8-sig")
    st.download_button("CSV 다운로드", data, f"{where}_{dt.now(KST):%Y%m%d}.csv", "text/csv", key=f"csv_{where}")

def ready_client():
    client = get_kis_client()
    if client.authenticate():
        return client
    st.error("한국투자증권 인증에 실패했어요. 1분 뒤에 다시 눌러 주세요.")
    return None

def nothing(client):
    st.warning("순위를 받지 못했어요. " + (client.last_error or "장이 시작되기 전에는 순위가 비어 있을 수 있어요."))

US_COLS = [("name", "종목명"), ("code", "코드"), ("price", "현재가(달러)"), ("pct", "등락률(%)"), ("amount", "거래대금(달러)")]
BASE_COLS = [("name", "종목명"), ("code", "코드"), ("price", "현재가"), ("pct", "등락률(%)"), ("amount", "거래대금(원)")]

def chase_risk(rows, pct):
    """급등한 날 따라 사면 특히 나빴던 까닭들. rows는 오늘까지의 일봉, pct는 오늘 등락률(%). 차트를 못 받았으면 아는 것만"""
    why = ["상한가"] if pct >= 29 else []
    if not rows or len(rows) < 41:
        return why
    close, vol = pd.Series([x["close"] for x in rows], dtype=float), [x.get("vol") or 0 for x in rows]
    mean = sum(vol[-21:-1]) / 20
    if mean > 0 and vol[-1] >= mean * 20:
        why.append(f"거래량 {vol[-1] / mean:.0f}배")
    many = int((close.pct_change().iloc[-21:-1] >= 0.1).sum())
    if many >= 4:
        why.append(f"한 달에 급등 {many + 1}번")
    line = close
    for _ in range(3):
        line = line.ewm(span=12, adjust=False).mean()
    far = (close.iloc[-1] / line.iloc[-1] - 1) * 100
    if far > 20:
        why.append(f"종합선보다 {far:.0f}% 위")
    return why

@st.fragment
def gain_tab(us=False):
    me = "ugain" if us else "gain"
    threshold = st.slider("상승률 기준 (%)", 5, 50 if us else 29, 10 if us else 15, key=f"{me}_min")
    if us:
        st.caption("1달러가 안 되거나 거래대금이 100만 달러보다 적은 종목은 뺐어요.")
    if st.button("찾기", key=f"{me}_go", type="primary"):
        client = ready_client()
        if client:
            bar = st.progress(0.0, "전체 종목의 등락률을 확인하는 중...")
            if us:
                top = [x for x in client.us_rank("gain", bar.progress) if x["price"] >= 1 and x["amount"] >= 1e6]
                found, error = {x["code"]: x for x in top if x["pct"] >= threshold}, client.last_error
            else:
                found = client.by_gain(threshold, lambda v: bar.progress(min(v, 1.0) * 0.6, "전체 종목의 등락률을 확인하는 중..."))
                error = client.last_error
                top = client.by_amount(lambda v: bar.progress(0.6 + v * 0.4, "거래대금을 확인하는 중..."))
            bar.empty()
            for x in top:  # 거래대금 순위에 있으면 정확한 값으로 바꿈
                if x["pct"] >= threshold:
                    found[x["code"]] = x
            if found and not us:
                bar = st.progress(0.0, "따라 사도 되는지 살펴보는 중...")
                for i, x in enumerate(sorted(found.values(), key=lambda x: -x["pct"])[:60]):
                    bar.progress((i + 1) / min(len(found), 60), f"따라 사도 되는지 살펴보는 중: {x['name']}")
                    days = share_chart(client, x["code"])
                    x.update(why=chase_risk(days, x["pct"]), seen=bool(days))
                bar.empty()
            if not found and not top:
                nothing(client)
            else:
                st.session_state[me] = {"rows": sorted(found.values(), key=lambda x: -x["pct"]), "min": threshold,
                                            "time": f"{dt.now(KST):%m월 %d일 %H:%M}", "error": error}
    got = st.session_state.get(me)
    if got:
        rows = got["rows"]
        st.markdown(f"**{got['min']}% 이상 오른 종목 {len(rows)}개** ({got['time']})")
        if got["error"]:
            st.caption(f"일부 조회가 실패해 빠진 종목이 있을 수 있어요: {got['error']}")
        for x in rows:
            x["sub"] = f"거래대금 {'' if x['exact'] else '약 '}{trade_amount(x)}"
            if x.get("why"):
                x["sub2"] = "⚠️ 추격 금지: " + ", ".join(x["why"])
            elif not us and not x.get("seen"):
                x["sub2"] = "차트를 받지 못해 살펴보지 못했어요"
        if us or not rows:
            result_cards(me, rows)
        else:
            st.warning("급등주를 다음 날 따라 사는 것은 지난 10년 평균으로 **손해**였어요. 사는 목록이 아니라 어떤 섹터가 움직이는지 보는 목록이에요. 특히 **다음 날 아침 7% 넘게 뛰어 시작하면** 사지 마세요.")
            calm, bad = [x for x in rows if not x.get("why")], [x for x in rows if x.get("why")]
            if calm:
                st.markdown(f"**바로 사지 말고 관심종목에 넣어 지켜보기 ({len(calm)})**")
                result_cards(me, calm, line=rows)
            if bad:
                st.markdown(f"**⚠️ 추격 금지 ({len(bad)})**")
                result_cards(f"{me}_no", bad, line=rows)
            with st.expander("추격 금지는 어떻게 정하나요"):
                st.markdown("2017~2026년에 하루 15% 넘게 오른 날 3만여 번에서, 다음 날 아침에 사서 10일 뒤 평균이 특히 나빴던 경우예요. (앞은 2017~2022년, 뒤는 2023~2026년)\n\n- **상한가**: -3.8%, -5.9%\n- **거래량이 20일 평균의 20배 넘음**: -3.4%, -4.3%\n- **앞 20거래일에 10% 넘게 오른 날이 네 번 이상**: -2.6%, -4.9%\n- **종합선보다 20% 넘게 위**: -2.5%, -3.4%\n\n"
                            "여기에 걸리지 않은 종목도 평균은 +3.3%, -0.7%로, 최근에는 이익이 없었어요. 장중에는 거래량과 가격이 바뀌므로 장이 끝난 뒤에 보세요.")
        if rows:
            csv_button("미국급등" if us else "급등", rows, US_COLS if us else BASE_COLS)

@st.fragment
def bb3_tab(us=False):
    me = "ubb3" if us else "bb3"
    count = st.slider("조사 종목 수 (거래대금 순)", 50, 200 if us else 300, 100 if us else 150, 50, key=f"{me}_n")
    st.caption(f"차트를 하나씩 받아서 {count}종목이면 {max(1, round(count * 0.35 / 60))}분쯤 걸려요. 끝날 때까지 화면을 닫지 마세요.")
    if st.button("찾기", key=f"{me}_go", type="primary"):
        client = ready_client()
        if client:
            bar = st.progress(0.0, "종목을 고르는 중...")
            top = (client.us_rank("amount") if us else client.by_amount())[:count]
            rows, fail = [], 0
            for i, x in enumerate(top):
                bar.progress((i + 1) / len(top), f"{x['name']} ({i + 1}/{len(top)})")
                data = (client.get_us_chart if us else client.get_daily_chart)(x["code"])
                sig = check_bb3_macd(data)
                if sig and sig["gap"] is not None:
                    rows.append({**x, "bb3": bool(sig["bb3_touch"]), "gold": "골든" in sig["macd_state"], "macd": sig["macd_state"], "gap": sig["gap"], "back": back_day(data)})
                else:
                    fail += 1
                time.sleep(0.06)
            bar.empty()
            if not top:
                nothing(client)
            else:
                st.session_state[me] = {"rows": rows, "fail": fail, "time": f"{dt.now(KST):%m월 %d일 %H:%M}"}
    got = st.session_state.get(me)
    if got:
        rows = got["rows"]
        for x in rows:
            x["sub"] = f"BB3 하단까지 {x['gap']:+.1f}%, MACD {x['macd'].replace(' ✅', '')}"
        both = [x for x in rows if x["bb3"] and x["gold"]]
        touch = sorted([x for x in rows if x["bb3"] and not x["gold"]], key=lambda x: x["gap"])
        gold = [x for x in rows if x["gold"] and not x["bb3"]]
        near = sorted([x for x in rows if not x["bb3"] and not x["gold"]], key=lambda x: x["gap"])[:10]
        st.markdown(f"**{len(rows)}종목을 조사했어요** ({got['time']})" + (f", 상장한 지 얼마 안 됐거나 차트를 못 받은 {got['fail']}종목은 뺐어요" if got["fail"] else ""))
        back = []
        for x in rows:
            b = x.get("back")
            x["back_text"] = f"{b['touch']} 닿음, {b['up']} 회복" if b else ""
            if b:
                line = f"${b['ma5']:,.2f}" if us else f"{b['ma5']:,.0f}원"
                back.append({**x, "sub": f"BB3 {b['touch']} 닿음, 5일선 {b['up']} 회복, 손절선(5일선) {line}"})
        back.sort(key=lambda x: (not x["back"]["last"], -x["amount"]))
        st.markdown(f"##### 🔴 BB3에 닿은 뒤 5일선 회복: {len(back)}개")
        st.caption("정해둔 규칙의 70% 매수 자리예요. 장중에는 종가가 정해지기 전이라 바뀔 수 있어요." if back
                   else "지금은 없어요. 자주 나오는 자리가 아니라 없는 날도 많아요.")
        result_cards(me + "b", back)
        for name, part in (("⭐ 둘 다: BB3 터치 + 골든크로스", both), ("🟢 BB3 하단 터치 (최근 5일)", touch),
                           ("🟠 MACD 골든크로스 (오늘)", gold), ("👀 BB3 하단에 가까운 10종목", near)):
            st.markdown(f"##### {name}: {len(part)}개")
            result_cards(me, part)
        if rows:
            csv_button("미국BB3MACD" if us else "BB3MACD", rows, (US_COLS if us else BASE_COLS) + [("bb3", "BB3 터치"), ("macd", "MACD"), ("gap", "BB3 하단까지(%)"), ("back_text", "5일선 회복")])

MID = 8.9e11  # 시가총액 300위쯤 (2026년 말 0.89조 원)
BIG = 4.5e12  # 시가총액 100위쯤 (2026년 말 4.7조 원)

@st.cache_resource
def eum_box():
    return {"state": {}, "scan": {}}

@st.cache_resource
def share_box():
    return {"charts": {}, "top": [], "top_time": 0.0, "lock": threading.Lock()}

def share_chart(client, code):
    """일봉. 10분 안에 받은 것이 있으면 같이 씀 (강한 추세와 신호 기록이 같은 것을 두 번 받지 않게)"""
    box = share_box()["charts"]
    if code in box and time.time() - box[code][0] < 600:
        return box[code][1]
    rows = (client.get_us_chart if ":" in code else client.get_daily_chart)(code)
    if rows:
        if len(box) > 400:
            box.clear()
        box[code] = (time.time(), rows)
    return rows

def long_chart(client, code):
    """일봉 약 270일. 신호가 언제 켜졌는지 알려면 최근 90일로는 모자람. 옛날 것은 하루에 한 번만 받음"""
    new = share_chart(client, code)
    if not new:
        return new
    box, today = share_box().setdefault("older", {}), f"{dt.now(KST):%Y%m%d}"
    if box.get(code, ("",))[0] != today:
        old = {}
        for k in (100, 235):
            part = None
            for _ in range(3):
                part = (client.get_us_chart if ":" in code else client.get_daily_chart)(code, until=datetime.datetime.now() - datetime.timedelta(days=k))
                if part is not None:
                    break
                time.sleep(0.4)
            if part is None:
                if k == 100:
                    return None  # 중간이 비면 신호가 틀리므로 다음에 다시
                break
            old.update({x["date"]: x for x in part})
        if len(box) > 400:
            box.clear()
        box[code] = (today, old)
    return [x for _, x in sorted({**box[code][1], **{x["date"]: x for x in new}}.items())]

def share_top(client):
    """한국 거래대금 30위. 한쪽이 받는 동안 다른 쪽은 기다렸다가 같이 씀"""
    box = share_box()
    with box["lock"]:
        if not box["top"] or time.time() - box["top_time"] > 300:
            box.update(top=client.by_amount()[:30], top_time=time.time())
        return [dict(x) for x in box["top"]]

def eum_now(client, code):
    """신음양 지금 상태. 10분 동안은 다시 받지 않음. 못 받으면 None"""
    box = eum_box()["state"]
    if code in box and time.time() - box[code][0] < 600:
        return box[code][1]
    rows = share_chart(client, code)
    y = eum_state(rows)
    if y:
        last, before = rows[-1]["close"], rows[-2]["close"]
        y["cross"] = rows[-y["since"]]["date"] if y["since"] else ""
        y.update(close=last, pct=(last / before - 1) * 100, day=rows[-1]["date"], stop=min(y["eum"], y["yang"]),
                 inside=bool(y["above"] and y["spot"] in ("pull", "hold")))
        box[code] = (time.time(), y)
    return y

def strong_scan(us, tick):
    """거래대금 30등까지에서 상승 추세인 종목. {market, rows, time, when}. 순위를 못 받으면 None"""
    client = ready_client()
    if not client:
        return None
    tick(0.02, "거래대금 상위 종목을 고르는 중...")
    top = client.us_rank("amount")[:30] if us else share_top(client)
    if not top:
        nothing(client)
        return None
    market = eum_now(client, "US:AMS:SPY" if us else "069500")  # S&P500, 코스피200 ETF
    rows = []
    for i, x in enumerate(top):
        tick(0.1 + 0.85 * (i + 1) / len(top), f"{x['name']} ({i + 1}/{len(top)})")
        y = eum_now(client, x["code"])
        if y and y["inside"]:
            cap = 0 if us else (client.get_price(x["code"]) or {}).get("cap", 0)
            rows.append({**y, **x, "rank": i + 1, "cap": cap, "news": None if us else client.news(x["code"], x["name"])})
    return {"market": market, "rows": rows, "count": len(top), "time": f"{dt.now(KST):%m월 %d일 %H:%M}", "when": time.time()}

def stop_text(x, us):
    far = (x["stop"] / x["price"] - 1) * 100 if x.get("price") else 0
    return f"손절선 {'$' + format(x['stop'], ',.2f') if us else format(x['stop'], ',.0f') + '원'} ({far:+.1f}%)"

def my_codes(us):
    """내 종목 {코드: 이름}"""
    if us:
        return {f"US:{x['exch']}:{x['sym']}": x["name"] for x in load_us()}
    return {x["code"]: x["name"] for x in load_rows()[0] if x.get("code")}

def strong_mine(us):
    """내 종목이 두 선 아래로 내려왔는지. 비밀번호를 넣은 사람에게만 보임"""
    if st.session_state.get("my_ok") != login_box()["round"]:
        st.caption("내 주식에서 비밀번호를 넣으면 내 종목의 매도 신호도 여기에 나와요.")
        return
    try:
        mine = my_codes(us)
    except StoreError as e:
        st.warning(str(e))
        return
    if not mine:
        return
    client = ready_client()
    if not client:
        return
    bar, rows, miss = st.empty(), [], 0
    for i, (code, name) in enumerate(mine.items()):
        bar.progress((i + 1) / len(mine), f"내 종목을 보는 중: {name}")
        y = eum_now(client, code)
        if y:
            rows.append({**y, "code": code, "name": name, "price": y["close"]})
        else:
            miss += 1
    bar.empty()
    down = sorted([x for x in rows if x["spot"] == "crash"], key=lambda x: x["crash"] or 999)
    keep = sorted([x for x in rows if x["spot"] != "crash"], key=lambda x: x["stop"] / x["price"], reverse=True)
    for x in down:
        ago = "오래전부터" if x["crash"] is None else "오늘" if x["crash"] == 1 else f"{x['crash'] - 1}거래일 전에"
        x["sub"], x["sub2"] = f"🔴 {ago} 두 선 아래. 규칙대로면 파는 자리", f"음 {x['eum']:,.{2 if us else 0}f} · 양 {x['yang']:,.{2 if us else 0}f}"
    for x in keep:
        x["sub"], x["sub2"] = stop_text(x, us), "상승 추세 유지" if x["inside"] else "두 선을 다 깨지는 않았지만 상승 추세도 아님"
    st.markdown(f"##### 🔴 내 종목 매도 신호: {len(down)}개")
    if down:
        result_cards(("u" if us else "") + "strong_sell", down, 60)
    else:
        st.caption("두 선 아래로 내려온 내 종목이 없어요.")
    if keep:
        with st.expander(f"✅ 아직 손절선 위인 내 종목 {len(keep)}개 (손절선에 가까운 순)"):
            result_cards(("u" if us else "") + "strong_keep", keep, 60)
    if miss:
        st.caption(f"상장한 지 얼마 안 됐거나 차트를 못 받은 {miss}종목은 뺐어요.")

def strong_view(us):
    """강한 추세: 거래대금 30등까지 + 상승 추세 + 시장 상태 + 내 종목 매도 신호"""
    me, box = ("u" if us else "") + "strong", eum_box()["scan"]
    again = st.button("새로 찾기", key=f"{me}_go")
    got = box.get(us)
    if again or not got or time.time() - got["when"] > 600:
        if again:
            eum_box()["state"].clear()
            share_box()["charts"].clear()
            share_box()["top_time"] = 0.0
        bar = st.progress(0.0, "찾는 중...")
        new = strong_scan(us, lambda v, t: bar.progress(min(v, 1.0), t))
        bar.empty()
        if new:
            box[us] = got = new
    if not got:
        return
    m, name = got["market"], "미국 시장 (S&P500)" if us else "한국 시장 (코스피200)"
    good = bool(m and m["inside"])
    if m:
        (st.success if good else st.warning)(f"**{name}: {'상승 추세예요' if good else '지금은 상승 추세가 아니에요'}**" + ("" if good else "\n\n규칙대로면 새로 사는 것은 쉬는 때예요."))
    else:
        st.info("시장 상태를 받지 못했어요.")
    strong_mine(us)
    fresh = lambda x: x["since"] is not None and x["since"] <= 6
    for x in got["rows"]:
        ago = f"{int(x['cross'][4:6])}/{int(x['cross'][6:])}" if x.get("cross") else "오래전"
        x["big"] = us or x["cap"] >= BIG
        x["sub"] = f"거래대금 {x['rank']}위 · {ago} 통과 · {stop_text(x, us)}"
        x["sub2"] = f"📰 {int(x['news'][0][4:6])}/{int(x['news'][0][6:])} {x['news'][1]}" if x.get("news") else ""
        x["size"] = f"{x['cap'] / 1e12:.1f}" if x["cap"] else ""
    st.markdown(f"**거래대금 {got['count']}등까지에서 찾았어요** ({got['time']})")
    big = [x for x in got["rows"] if x["big"]]
    for title, tag, part in (("🔥 막 시작된 추세", "new", sorted([x for x in big if fresh(x)], key=lambda x: (x["since"], x["rank"]))),
                             ("📈 추세 이어가는 중", "hold", [x for x in big if not fresh(x)]),
                             ("⚡ 이슈 종목 (작은 회사)", "issue", sorted([x for x in got["rows"] if not x["big"]], key=lambda x: (x["since"] or 999, x["rank"])))):
        if tag == "issue" and us:
            continue
        st.markdown(f"##### {title}: {len(part)}개")
        if tag == "issue" and part:
            st.caption("시가총액 4조 5천억 원이 안 되거나 크기를 모르는 종목이에요. 작은 급등주까지 넣은 5년 시험에서는 평균 손실이었으니 조심하세요.")
        result_cards(f"{me}_{tag}", part, 30)
    with st.expander("규칙과 5년 시험 결과"):
        st.markdown("1. **종목**: 큰 회사이면서 거래대금 30등까지\n2. **시장**: 시장도 상승 추세일 때만 새로 사기\n3. **사기**: 음선이 양선 위로 올라오고 주가가 두 선 위일 때\n"
                    "4. **팔기**: 종가가 두 선 아래로 내려오면 다음 날 아침에 모두\n5. **다시 사기**: 두 선 위로 돌아오면 다시\n6. **금액**: 한 종목에 전체의 10분의 1까지")
        st.markdown("한국 주식 2021년 말~2026년 말 시험: 이긴 비율 **32%**, 한 번에 평균 **+3.6%**, 10종목에 나누면 5년 **+78%** (시장 +59%), 중간에 가장 크게 줄었을 때 **-40%**. "
                    "여러 방법 가운데 좋았던 것을 고른 숫자라 실제로는 이보다 못할 수 있어요." + (" 미국 주식으로는 시험하지 않았어요." if us else ""))
    st.caption("장중에는 신호가 바뀔 수 있어요. 장이 끝난 뒤 종가로 확인하세요. 손절선은 음선과 양선 가운데 낮은 쪽이고 날마다 바뀌어요.")
    if got["rows"]:
        csv_button("미국강한추세" if us else "강한추세", got["rows"], (US_COLS if us else BASE_COLS + [("size", "시가총액(조)")]) + [("eum", "음"), ("yang", "양"), ("stop", "손절선"), ("text", "상태")])

# 신호 기록: 나온 신호를 저절로 적어 두고 규칙대로 사고팔았다면 어땠는지 봄 (실제 주문은 하지 않음)
@st.cache_resource
def sign_box():
    return {"list": None, "slot": "", "tried": 0.0, "busy": False, "err": "", "time": "", "lock": threading.Lock()}

def closed_days(rows):
    """장이 끝난 날까지만. 장중에는 오늘 봉을 뺌"""
    now = dt.now(KST)
    if rows and rows[-1]["date"] == f"{now:%Y%m%d}" and now.time() < datetime.time(15, 40):
        rows = rows[:-1]
    return rows or []

def sign_lines(rows):
    """날마다 (음, 양). 자료가 모자란 날은 None"""
    mid = lambda i, n: (max(x["high"] for x in rows[i - n + 1:i + 1]) + min(x["low"] for x in rows[i - n + 1:i + 1])) / 2
    return [(mid(i, 26), mid(i, 52)) if i >= 51 else None for i in range(len(rows))]

def sign_starts(rows, days=5):
    """최근 며칠 안에 새로 사는 신호가 난 자리(번호)들. 벌써 깨진 것도 넣어야 짧은 손실이 빠지지 않음"""
    found, every = None, []
    for i, v in enumerate(sign_lines(rows)):
        if v is None:
            continue
        c = rows[i]["close"]
        if v[0] <= v[1] or c < min(v):
            found = None
        elif found is None and c > max(v):
            found = i
            every.append(i)
    return [i for i in every if i >= len(rows) - days]

def sign_follow(x, rows):
    """신호 다음 날 시가에 사고, 종가가 두 선 아래인 날의 다음 날 시가에 팔았다고 하고 적음"""
    if x.get("sell") or not rows:
        return x
    x = dict(x)
    after = [i for i, y in enumerate(rows) if y["date"] > x["sig"]]
    if not x.get("buy"):
        if not after:
            return x
        x["buy"] = rows[after[0]]["date"]
    for y in rows:
        if y["date"] == x["buy"]:
            x["bp"] = y["open"]  # 나중에 주식이 나뉘어도 맞게 새로 읽음
    lines, x["out"] = sign_lines(rows), ""
    for i in after:
        if rows[i]["date"] < x["buy"]:
            continue
        x.update(last=rows[i]["date"], lp=rows[i]["close"])
        if lines[i] and rows[i]["close"] < min(lines[i]):
            if i + 1 < len(rows):
                x.update(sell=rows[i + 1]["date"], sp=rows[i + 1]["open"], out="")
            else:
                x["out"] = rows[i]["date"]
            break
    if lines[-1]:
        x["stop"] = min(lines[-1])
    return x

def sign_gain(x):
    """비용 0.25%를 뺀 수익률(%). 아직 사기 전이면 None"""
    price = x.get("sp") or x.get("lp")
    return (price / x["bp"] * 0.9975 - 1) * 100 if x.get("bp") and price else None

def sign_load():
    load_rows()
    state, box = store_state(), sign_box()
    if box["list"] is None and state["id"]:
        files = _github("GET", f"/gists/{state['id']}")["files"]
        try:
            box["list"] = json.loads(_box().decrypt(files["signal.txt"]["content"].encode())) if "signal.txt" in files else []
        except StoreError:
            raise
        except Exception:
            raise StoreError("저장된 신호 기록을 열지 못했어요. 잠시 뒤 다시 해 주세요.")
    return box["list"]

def sign_work():
    """순위와 차트를 받아 새 신호를 적고, 적어 둔 것의 결과를 이어서 적음"""
    saved = sign_load()
    if saved is None:
        raise StoreError("내 주식에 종목을 하나라도 저장하면 기록을 시작해요.")
    client, charts = get_kis_client(), {}
    if not client.authenticate():
        raise StoreError("한국투자증권 인증에 실패했어요.")
    def chart(code):
        if code not in charts:
            charts[code] = closed_days(share_chart(client, code))
        return charts[code]
    new = [sign_follow(x, chart(x["code"])) if not x.get("sell") else x for x in saved]
    now = dt.now(KST)
    resting = now.weekday() > 4 or not datetime.time(8, 50) <= now.time() < datetime.time(15, 40)
    top = share_top(client) if resting else []
    if resting and not top:
        raise StoreError("거래대금 순위를 받지 못했어요.")
    market = chart("069500") if top else []
    for i, x in enumerate(top):
        rows, cap = chart(x["code"]), None
        for at in sign_starts(rows):
            sig = rows[at]["date"]
            if any(not y.get("sell") or y["sig"] >= sig for y in new if y["code"] == x["code"]):
                continue
            m = eum_state([y for y in market if y["date"] <= sig])
            if cap is None:
                cap = (client.get_price(x["code"]) or {}).get("cap", 0)
            new.append(sign_follow({"code": x["code"], "name": x["name"], "sig": sig, "rank": i + 1, "big": cap >= BIG,
                                    "good": bool(m and m["above"] and m["spot"] in ("pull", "hold"))}, rows))
    new = sorted(new, key=lambda y: y["sig"])[-600:]
    if new != saved:
        text = _box().encrypt(json.dumps(new, ensure_ascii=False).encode()).decode()
        _github("PATCH", f"/gists/{store_state()['id']}", json={"files": {"signal.txt": {"content": text}}})
    sign_box().update(list=new, time=f"{now:%m월 %d일 %H:%M}", err="")

def keep_signs(force=False):
    """장이 끝난 뒤와 다음 날, 앱을 열면 화면 뒤에서 한 번씩 적음"""
    if not GIST_TOKEN:
        return
    box, now = sign_box(), dt.now(KST)
    slot = f"{now:%Y%m%d}{'b' if now.time() >= datetime.time(15, 40) else 'a'}"
    with box["lock"]:
        if box["busy"] or (not force and (box["slot"] == slot or time.time() - box["tried"] < 300)):
            return
        box.update(busy=True, tried=time.time())
    def work():
        try:
            sign_work()
            box["slot"] = slot
        except StoreError as e:
            box["err"] = str(e)
        except Exception:
            box["err"] = "기록하다가 멈췄어요. 잠시 뒤 저절로 다시 해요."
        finally:
            box["busy"] = False
    threading.Thread(target=work, daemon=True).start()

@st.fragment(run_every=5)
def sign_wait():
    if not sign_box()["busy"]:
        st.rerun()
    st.info("신호를 적는 중이에요. 1분쯤 걸려요. 다른 화면을 보셔도 돼요.")

def sign_view():
    if st.session_state.get("my_ok") != login_box()["round"]:
        st.info("내 주식에서 비밀번호를 넣으면 신호 기록이 나와요.")
        return
    if not GIST_TOKEN:
        st.info("종목을 앱에 저장하도록 설정하면 쓸 수 있어요.")
        return
    keep_signs()
    box = sign_box()
    if box["busy"]:
        sign_wait()
    elif box["err"]:
        st.warning(box["err"])
    try:
        items = sign_load() or []
    except StoreError as e:
        st.warning(str(e))
        return
    st.caption("강한 추세에서 새로 나온 신호를 저절로 적고, 규칙대로 사고팔았다면 어땠는지 보여줘요. **실제로 주문하지는 않아요.**" + (f" ({box['time']} 기준)" if box["time"] else ""))
    if not items:
        if not box["busy"]:
            st.info("아직 적힌 신호가 없어요. 새 신호가 나오면 저절로 적혀요.")
        return
    items = [{**x, "gain": sign_gain(x)} for x in items]
    kind = st.pills("모아 보기", ["규칙대로", "큰 회사", "이슈 종목", "모두"], default="규칙대로", key="sign_kind", label_visibility="collapsed") or "규칙대로"
    fit = [x for x in items if {"규칙대로": x["big"] and x["good"], "큰 회사": x["big"], "이슈 종목": not x["big"], "모두": True}[kind]]
    st.caption({"규칙대로": "큰 회사이고, 신호가 난 날 시장도 상승 추세였던 것만", "큰 회사": "시장이 나쁠 때 나온 신호까지 모두", "이슈 종목": "거래대금이 몰린 작은 회사", "모두": "적힌 신호 전부"}[kind])
    done, live = [x for x in fit if x.get("sell")], [x for x in fit if not x.get("sell") and x["gain"] is not None]
    wait = [x for x in fit if x["gain"] is None]
    won = lambda v: f"{v * 1e4:+,.0f}원"  # 100만 원씩 샀을 때
    mean = lambda v: sum(x["gain"] for x in v) / len(v) if v else 0
    win = sum(x["gain"] > 0 for x in done)
    cells = [("끝난 매매", f"{len(done)}번", None), ("이긴 비율", f"{win / len(done) * 100:.0f}% ({win}/{len(done)})" if done else "아직 없음", None),
             ("끝난 것 한 번 평균", f"{mean(done):+.1f}%" if done else "아직 없음", mean(done)), ("보유 중", f"{len(live)}종목, 평균 {mean(live):+.1f}%" if live else "없음", mean(live)),
             ("100만 원씩 샀다면 모두", won(sum(x["gain"] for x in done + live)), sum(x["gain"] for x in done + live))]
    test_table(cells)
    if len(done) < 20:
        st.caption(f"끝난 매매가 {len(done)}번뿐이라 아직 판단하기 일러요. 20~30번은 쌓인 뒤에 보세요.")
    day = lambda d: f"{int(d[4:6])}/{int(d[6:])}"
    def cards(tag, title, part):
        if part:
            st.markdown(f"##### {title}: {len(part)}개")
            result_cards(f"sign_{tag}", part, 60)
    for x in fit:
        x["pct"], x["price"] = x["gain"] or 0, x.get("sp") or x.get("lp") or 0
        x["none"] = x["gain"] is None
        x["sub"] = f"{day(x['sig'])} 신호" + (f" · {day(x['buy'])} {x['bp']:,.0f}원에 삼" if x.get("bp") else " · 다음 거래일 시가에 살 차례")
        x["sub2"] = f"{day(x['sell'])} {x['sp']:,.0f}원에 팖" if x.get("sell") else f"🔴 {day(x['out'])} 두 선을 깸. 다음 거래일 시가에 팔 차례" if x.get("out") else f"손절선 {x['stop']:,.0f}원" if x.get("stop") else ""
    cards("wait", "🆕 살 차례", wait)
    cards("out", "🔴 팔 차례", [x for x in live if x.get("out")])
    cards("live", "📈 보유 중", sorted([x for x in live if not x.get("out")], key=lambda x: -x["gain"]))
    past = sorted(done, key=lambda x: x["sell"], reverse=True)
    seen, once, more = set(), [], []  # 같은 종목이 여러 번이면 카드는 최근 것만, 나머지는 CSV에
    for x in past:
        (more if x["code"] in seen else once).append(x)
        seen.add(x["code"])
    cards("done", "끝난 매매", once)
    if more:
        st.caption(f"같은 종목의 예전 매매 {len(more)}번은 CSV에 있어요.")
    st.caption("퍼센트는 산 값에서 지금까지(또는 판 값까지)의 수익률이고 비용 0.25%를 뺐어요. 앱을 연 날의 거래대금 30위에서 찾으므로 장이 끝난 뒤 날마다 한 번 여는 것이 가장 정확해요.")
    if fit:
        csv_button("신호기록", fit, [("name", "종목명"), ("code", "코드"), ("sig", "신호 난 날"), ("buy", "산 날"), ("bp", "산 값"), ("sell", "판 날"), ("sp", "판 값"), ("gain", "수익률(%)"), ("big", "큰 회사"), ("good", "시장 상승")])
    if not box["busy"] and st.button("지금 새로 적기", key="sign_go"):
        keep_signs(True)
        st.rerun(scope="fragment")

LIGHT_DAYS = (10, 15, 20, 30, 40)

def light_state(rows):
    """시장 신호등: 가자(지수평균 세 번)를 다섯 기간으로 보고 초록이 몇 개인지. rows는 옛날부터 [(날짜, 시, 고, 저, 종)]. 자료가 모자라면 None"""
    if len(rows) < 300:
        return None
    close = pd.Series([x[4] for x in rows], dtype=float)
    lines = []
    for n in LIGHT_DAYS:
        x = close
        for _ in range(3):
            x = x.ewm(span=n, adjust=False).mean()
        lines.append((x.diff() > 0).to_numpy())
    count = np.sum(lines, axis=0)
    change = [i for i in range(200, len(rows)) if count[i] != count[i - 1]]
    each = []
    for on in lines:
        k = len(on) - 1
        while k > 200 and on[k - 1] == on[-1]:
            k -= 1
        each.append((bool(on[-1]), rows[k][0]))
    # 지난 시세에 그대로 해 봄: 종가로 본 개수만큼을 다음 날 종가에 맞추고, 바꾼 금액의 0.1%를 비용으로
    start, move = 200, close.pct_change().fillna(0).to_numpy()
    hold = np.r_[0, 0, count[:-2] / 5]
    grow = 1 + hold * move - np.abs(np.diff(np.r_[0, hold])) * 0.001
    way, keep = np.cumprod(grow[start:]), np.cumprod(1 + move[start:])
    score = lambda e: ((e[-1] - 1) * 100, (1 - e / np.maximum.accumulate(e)).max() * 100)
    return {"count": int(count[-1]), "day": rows[-1][0], "close": rows[-1][4], "each": each, "from": rows[start][0], "way": score(way), "keep": score(keep),
            "log": [(rows[i][0], int(count[i - 1]), int(count[i])) for i in change[-6:]][::-1]}

def light_one(rows):
    """종목 신호등. 3중 EMA 오실레이터(12일)가 0보다 크고 시그널(9일) 위면 초록, 0보다 크기만 하면 노랑, 0 아래면 빨강. 장이 끝난 날까지만 봄"""
    rows = closed_days(rows)
    if len(rows) < 70:
        return None
    x = close = pd.Series([r["close"] for r in rows], dtype=float)
    for _ in range(3):
        x = x.ewm(span=12, adjust=False).mean()
    osc = (x.pct_change() * 100).fillna(0)
    sig = osc.ewm(span=9, adjust=False).mean()
    lamp = np.where(osc <= 0, 0, np.where(osc > sig, 2, 1))
    top, low = (pd.Series([r[k] for r in rows], dtype=float).rolling(14).agg(f) for k, f in (("high", "max"), ("low", "min")))
    run = ((close - top) / (top - low).where(top > low) * 100).fillna(-50)  # 먼저달려 14
    hit = bool(run.iloc[-1] >= -20 and run.iloc[-2] < -20 and close.iloc[-1] > x.iloc[-14] and lamp[-1] == 2)
    mid = lambda n: (pd.Series([r["high"] for r in rows], dtype=float).rolling(n).max() + pd.Series([r["low"] for r in rows], dtype=float).rolling(n).min()) / 2
    vol = pd.Series([r.get("vol") or 0 for r in rows], dtype=float)
    push = (vol / vol.shift(1).rolling(20).mean().where(lambda v: v > 0)).to_numpy()  # 그날 거래량이 앞 20일 평균의 몇 배인지
    above, one, one_days, began, far = (mid(26) > mid(52).shift(25)).to_numpy(), False, 0, None, 0.0  # 종합: 초록이고 음양도 켜지면 켜지고, 빨강이면 꺼짐
    for i in range(76, len(lamp)):
        was, one = one, lamp[i] > 0 if one else bool(lamp[i] == 2 and above[i])
        one_days = one_days + 1 if was == one else 1
        if one and not was:
            began, far = float(push[i]) if push[i] == push[i] else None, float(close.iloc[i] / x.iloc[i] - 1) * 100  # 켜진 날 종가가 선보다 몇 % 위였는지
    k = len(lamp) - 1
    while k > 40 and lamp[k - 1] == lamp[-1]:
        k -= 1
    return {"lamp": int(lamp[-1]), "since": None if k == 40 else len(lamp) - k, "turn": rows[k]["date"], "osc": float(osc.iloc[-1]), "hit": hit, "above": bool(above[-1]), "one": bool(one), "push": began if one else None, "far": far if one else 0.0, "ma": bool(close.iloc[-1] > close.iloc[-120:].mean()) if len(rows) >= 120 else None, "one_days": one_days, "line": float(x.iloc[-14]), "price": float(close.iloc[-1]),
            "pct": float(close.iloc[-1] / close.iloc[-2] - 1) * 100}

LAMPS = ("🔴", "🟡", "🟢")

def light_text(y):
    ago = "오래전부터" if y["since"] is None else f"{int(y['turn'][4:6])}/{int(y['turn'][6:])}부터 {y['since']}일째"
    return f"{LAMPS[y['lamp']]} {ago} · 종합 " + (f"{'켜짐' if y['one'] else '꺼짐'} {y['one_days']}일째" + ("" if not y["one"] or y["one_days"] > 3 else f", ⚠️ {sign_doubt(y)}" if sign_doubt(y) else f", 거래량 {y['push']:.1f}배" if y["push"] is not None else "") if y["one_days"] else "자료 부족")

def sign_doubt(y):
    """막 켜진 신호가 가짜일 수 있는 까닭. 없으면 빈 글"""
    out = [f"거래량 {y['push']:.1f}배로 부족"] if y["push"] is not None and y["push"] < 1 else []
    return ", ".join(out + ([f"선보다 {y['far']:.0f}% 위라 과열"] if y["far"] > 20 else []))

def light_word(y, calm):
    """종합 신호를 한마디로: (제목, 설명)"""
    if not y["one_days"]:
        return "자료 부족", "상장한 지 얼마 안 돼 아직 판단할 수 없어요."
    if y["one"] and y["one_days"] <= 3 and sign_doubt(y):
        return "⚠️ 막 켜졌지만 조심할 신호예요", f"{sign_doubt(y)}. 이런 신호는 성적이 나빴어서 규칙대로면 사지 않아요."
    if y["one"] and y["one_days"] <= 3:
        return ("⭐ 막 켜졌어요", "규칙대로면 사는 자리예요.") if calm else ("⭐ 막 켜졌지만 시장이 약해요", "시장이 120일 평균 아래라 규칙대로면 새로 사지 않아요.")
    if y["one"]:
        return f"켜진 지 {y['one_days']}일째", "가지고 있으면 그대로 두는 자리예요." + ("" if calm else " 시장이 약해서 규칙대로면 새로 사지는 않아요.")
    if y["lamp"] == 0:
        return "꺼짐", "신호등이 빨강이라 규칙대로면 가지고 있지 않는 자리예요."
    return "꺼짐", "신호등이 초록이고 음양도 켜지면 사는 자리가 돼요." if y["lamp"] != 2 and not y["above"] else "신호등은 초록이지만 음양이 아직 꺼져 있어요." if y["lamp"] == 2 else "음양은 켜졌고, 신호등이 초록이 되면 사는 자리가 돼요."

def light_find(us, calm):
    """종목 이름으로 찾아 종합 신호 보기"""
    me, names = "ulight_see" if us else "light_see", search_names(us)
    if not names:
        st.selectbox("종목 검색", [], index=None, placeholder="🔍 종목 이름을 준비하는 중이에요", disabled=True, key=f"{me}_wait", label_visibility="collapsed")
        return
    text = pick_box(st.selectbox, "종목 검색", names, index=None, placeholder="🔍 종목 이름이나 코드 (예: " + ("엔비디아)" if us else "삼성전자)"), key=f"{me}_text", label_visibility="collapsed")
    text = typed_name(us, text, f"{me}_near") if text else None
    if not text:
        return
    code, name = search_code(us, text)
    client = ready_client()
    if not client:
        return
    with st.spinner(f"{name} 신호를 보는 중..."):
        y = light_one(long_chart(client, code) or [])
    if not y:
        st.warning(f"{name}은(는) 상장한 지 얼마 안 됐거나 차트를 받지 못했어요.")
        return
    title, why = light_word(y, calm)
    dot = lambda c, t: f"<span style='display:inline-block;width:13px;height:13px;border-radius:50%;background:{c};margin-right:6px;vertical-align:-1px'></span>{t}"
    st.markdown(f"<div style='border:1px solid rgba(128,128,128,.35);border-radius:16px;padding:16px;margin:4px 0'><div style='font-size:14px;opacity:.8'>{html.escape(name)} 종합 신호</div>"
                f"<div style='font-size:22px;font-weight:700;margin:2px 0'>{title}</div><div style='font-size:15px'>{why}</div>"
                f"<div style='display:flex;flex-wrap:wrap;gap:6px 18px;font-size:14px;margin-top:12px'><span>{dot(('#e5383b', '#e0a100', '#12a838')[y['lamp']], '신호등 ' + ('빨강', '노랑', '초록')[y['lamp']])}</span>"
                f"<span>{dot('#12a838' if y['above'] else '#e5383b', '음양 ' + ('켜짐' if y['above'] else '꺼짐'))}</span><span>{dot('#12a838' if calm else '#e5383b', '시장 ' + ('120일 위' if calm else '120일 아래'))}</span></div></div>", unsafe_allow_html=True)
    result_cards(me, [{**y, "code": code, "name": name, "sub": "마지막으로 장이 끝난 날 기준. 누르면 종합 차트가 나와요"}])

def light_stocks(us, client, calm):
    """내 종목의 신호등과, 막 초록이 켜진 종목 찾기"""
    me = "ulight" if us else "light"
    st.markdown("##### 종목 검색")
    st.fragment(light_find, run_every=None if search_names(us) else 4)(us, calm)
    if st.session_state.get("my_ok") != login_box()["round"]:
        st.caption("내 주식에서 비밀번호를 넣으면 내 종목의 신호등도 여기에 나와요.")
    else:
        try:
            mine = my_codes(us)
        except StoreError as e:
            mine = {}
            st.warning(str(e))
        bar, rows = st.empty(), []
        for i, (code, name) in enumerate(mine.items()):
            bar.progress((i + 1) / len(mine), f"내 종목을 보는 중: {name}")
            y = light_one(long_chart(client, code) or [])
            if y:
                rows.append({**y, "code": code, "name": name, "sub": light_text(y)})
        bar.empty()
        if mine:
            st.markdown("##### 내 종목 신호등")
            for lamp, title in ((0, "빨강: 규칙대로면 파는 자리"), (1, "노랑: 가지고 있으면 그대로, 새로 사지는 않기"), (2, "초록: 오름세가 강한 중")):
                part = sorted([x for x in rows if x["lamp"] == lamp], key=lambda x: x["since"] or 999)
                if part:
                    st.markdown(f"**{LAMPS[lamp]} {title} ({len(part)}개)**")
                    result_cards(f"{me}_my{lamp}", part, 60)
            if len(rows) < len(mine):
                st.caption(f"상장한 지 얼마 안 됐거나 차트를 못 받은 {len(mine) - len(rows)}종목은 뺐어요.")
    st.markdown("##### 진입 타점 찾기")
    st.caption("⭐ 종합은 신호등이 초록이고 음양도 켜진 종목이에요. 🎯 타점은 먼저달려가 과열로 막 들어가고, 주가가 추세선 위이고, 신호등이 초록인 종목이에요. 마지막으로 장이 끝난 날 기준이에요.")
    if st.button("찾기 (거래대금 100등까지)", key=f"{me}_go", type="primary"):
        bar = st.progress(0.0, "거래대금 상위 종목을 고르는 중...")
        top, found = (client.us_rank("amount") if us else client.by_amount())[:100], []
        for i, x in enumerate(top):
            bar.progress((i + 1) / len(top), f"{x['name']} ({i + 1}/{len(top)})")
            y = light_one(share_chart(client, x["code"]) or [])
            if y and y["lamp"] == 2:  # 초록인 것만 긴 자료로 다시 봄
                y = light_one(long_chart(client, x["code"]) or []) or y
            if y and y["lamp"] == 2 and (y["hit"] or y["one"] and y["one_days"] <= 3 or y["since"] and y["since"] <= 3):
                found.append({**x, **y, "price": x["price"], "pct": x["pct"], "sub": f"거래대금 {i + 1}위 · {light_text(y)}"})
        bar.empty()
        if top:
            st.session_state[f"{me}_found"] = (sorted(found, key=lambda x: x["since"] or 999), f"{dt.now(KST):%m월 %d일 %H:%M}")
        else:
            nothing(client)
    got = st.session_state.get(f"{me}_found")
    if got:
        whole = sorted([x for x in got[0] if x["one"] and x["one_days"] <= 3], key=watch_rank)
        rest = [x for x in got[0] if x not in whole]
        hits, fresh = [x for x in rest if x["hit"]], [x for x in rest if not x["hit"]]
        if not calm:
            st.warning("지금은 시장이 120일 평균 아래라 규칙대로면 새로 사지 않는 때예요.")
        st.markdown(f"**⭐ 3일 안에 종합이 켜진 종목 {len(whole)}개** ({got[1]})")
        result_cards(f"{me}_one", whole, 40)
        st.markdown(f"**🎯 타점이 나온 종목 {len(hits)}개** ({got[1]})")
        result_cards(f"{me}_hit", hits, 40)
        st.markdown(f"**🟢 3일 안에 초록이 된 종목 {len(fresh)}개**")
        result_cards(f"{me}_new", fresh, 40)

# 시가총액 300위 안 (2026년 12월 30일). 작은 종목은 시험 성적이 나빠서 찾지 않음
TOP300 = "005930 000660 402340 373220 207940 005380 009150 032830 068270 105560 028260 000270 012330 055550 012450 034730 006400 034020 086790 329180 066570 000810 035420 010120 011200 005490 018260 316140 298040 267260 051910 010130 009540 015760 086280 096770 003670 033780 042660 017670 003550 042700 272210 006800 024110 035720 010140 028050 196170 307950 267250 247540 0126Z0 030200 005830 278470 010950 180640 003490 047810 277810 086520 323410 064400 047050 000720 079550 443060 000150 259960 005940 071050 011070 003230 352820 064350 161390 090430 006260 326030 016360 000500 036930 021240 078930 032640 009830 000250 039490 128940 000100 007660 000880 029780 047040 271560 241560 377300 175330 004020 010060 062040 053800 267270 310210 108490 001440 138930 036570 058470 008930 028300 018880 222800 454910 353200 001450 192820 002380 022100 001040 039030 088350 051900 034220 011790 403870 240810 012750 036460 031980 009420 000990 028670 052690 302440 103590 111770 066970 298380 035250 161890 007340 011780 097950 450080 085620 457190 181710 006360 020150 004990 087010 251270 011170 226950 004170 141080 031210 437730 017800 004800 139130 145020 082740 282330 058610 140410 214450 218410 026960 178320 005850 319660 095340 030530 009970 489790 005440 004370 204320 041510 383220 003690 001720 319400 023530 002790 089860 010170 139480 281820 000240 014680 068760 112610 018670 095610 064760 375500 336260 237690 279570 078600 035900 257720 214370 263750 131290 357780 007070 294870 006040 229640 023590 030000 347850 020560 098460 069960 462870 214150 080220 007810 005290 081660 051600 000120 440110 347700 323280 084370 073240 001800 032820 483650 036540 439260 103140 067310 001430 011210 006280 007390 083650 293490 100790 008770 204270 950260 0009K0 003380 043260 001120 006120 445680 012630 232140 071970 475150 195940 060370 096530 415640 322000 005070 280360 007310 298020 468530 0091L0 001740 241710 099320 039200 069620 328130 290650 131970 140860 089030 121600 295310 192080 086450 120110 097230 300720 003240 082920 420770 356860 003540 032500 000080 476830 030190 003090 056190 065350"

def cross_one(rows):
    """주가가 종합선(3중 EMA 12) 아래에 있다가 처음 위에서 끝난 날. 지금도 위에 있고 뚫은 지 3일 안일 때만. 장이 끝난 날까지만 봄"""
    rows = closed_days(rows)
    if len(rows) < 70:
        return None
    line = close = pd.Series([r["close"] for r in rows], dtype=float)
    for _ in range(3):
        line = line.ewm(span=12, adjust=False).mean()
    up, j = (close > line).tolist(), len(rows) - 1
    while j > 40 and up[j]:
        j -= 1
    age = len(rows) - 1 - j  # 1이면 마지막 장에 뚫음
    if up[j] or not 1 <= age <= 3:
        return None
    k = j
    while k >= 40 and not up[k]:
        k -= 1
    first, vol = j + 1, [r.get("vol") or 0 for r in rows]
    mean = sum(vol[first - 20:first]) / 20
    return {"age": age, "below": j - k, "long": k < 40, "day": rows[first]["date"], "push": vol[first] / mean if mean > 0 else None, "over": float(close.iloc[-1] / line.iloc[-1] - 1) * 100}

def cross_view(us):
    """종합선을 처음 뚫은 종목 찾기"""
    me = "ucross" if us else "cross"
    st.caption("주가가 **종합선 아래에 계속 있다가 처음으로 선 위에서 끝난 날**을 찾아요. " + ("미국 거래대금 100등까지" if us else "시가총액 300등까지와 오늘 거래대금 100등까지") + "에서 찾고 1~2분쯤 걸려요. 마지막으로 장이 끝난 날 기준이에요.")
    if st.button("찾기", key=f"{me}_go", type="primary"):
        client = ready_client()
        if client:
            bar = st.progress(0.0, "종목을 고르는 중...")
            live = (client.us_rank("amount") if us else client.by_amount())[:100]
            todo = {x["code"]: x["name"] for x in live}
            if not us:
                try:
                    names = {c: n for n, c in load_codes().items()}
                except Exception:
                    names = {}
                todo = {**{c: names[c] for c in TOP300.split() if c in names}, **todo}
            found, miss, now = [], 0, {x["code"]: x for x in live}
            for i, (code, name) in enumerate(todo.items()):
                bar.progress((i + 1) / len(todo), f"{name} ({i + 1}/{len(todo)})")
                rows = share_chart(client, code)
                if not rows:
                    miss += 1
                    continue
                y = cross_one(rows)
                if y and y["below"] >= 5:
                    z = light_one(long_chart(client, code) or rows) or {}
                    last = now.get(code) or {"price": rows[-1]["close"], "pct": (rows[-1]["close"] / rows[-2]["close"] - 1) * 100}
                    found.append({**y, "code": code, "name": name, "price": last["price"], "pct": last["pct"], "lamp": z.get("lamp"), "one": bool(z.get("one"))})
                if code not in now:
                    time.sleep(0.04)
            bar.empty()
            if todo:
                share_box()[me] = (found, f"{dt.now(KST):%m월 %d일 %H:%M}", len(todo) - miss)
            else:
                nothing(client)
    got = share_box().get(me)
    if not got:
        return
    need = st.pills("뚫기 전에 선 아래에 있던 날", [5, 10, 20, 40], default=10, key=f"{me}_n", format_func=lambda n: f"{n}일 넘게") or 10
    rows = [dict(x) for x in got[0] if x["below"] >= need]
    for x in rows:
        sign = "" if x["lamp"] is None else f"{LAMPS[x['lamp']]} 종합 {'켜짐' if x['one'] else '꺼짐'} · "
        x["sub"] = sign + f"선 아래 {x['below']}일{'+' if x['long'] else ''} 만에"
        x["sub2"] = f"선보다 {x['over']:+.1f}%" + (f" · 뚫은 날 거래량 {x['push']:.1f}배" if x["push"] is not None else "")
    st.markdown(f"**{got[2]}종목에서 {len(rows)}개를 찾았어요** ({got[1]})")
    order = lambda x: (not x["one"], -(x["lamp"] or 0), -x["below"])
    for title, part in (("🆕 마지막 장에 처음 뚫음", [x for x in rows if x["age"] == 1]), ("1~2일 전에 뚫고 아직 선 위", [x for x in rows if x["age"] > 1])):
        part = sorted(part, key=order)
        st.markdown(f"##### {title} ({len(part)})")
        if part:
            result_cards(f"{me}_{'new' if title[0] == '🆕' else 'old'}", part, 60)
    st.info("**뚫은 것만으로는 살 까닭이 되지 않았어요.** 2017~2026년 국내 시가총액 300등까지에서 20일 뒤 평균이 아무 날이나 산 것과 비슷했고, 다시 선 아래로 내려올 때 팔면 네 번 중 세 번은 손실이었어요. 관심종목에 넣어 두고 **종합이 켜지는지** 지켜보는 목록으로 쓰세요." + (" 미국 주식으로는 시험하지 않았어요." if us else ""))

def light_view(us=False):
    """시장 신호등과 종목 신호등"""
    client = ready_client()
    if not client:
        return
    market = "미국 시장 (S&P500)" if us else "한국 시장 (코스피200)"
    with st.spinner("시장을 보는 중..."):
        past = five_years(client, "US:AMS:SPY" if us else "069500")
        if past and past[-1][0] == f"{dt.now(KST):%Y%m%d}" and not us and dt.now(KST).time() < datetime.time(15, 40):
            past = past[:-1]  # 장중에는 어제까지만
        y = light_state(past)
    if not y:
        st.warning("시장 시세를 받지 못했어요. 잠시 뒤에 다시 눌러 주세요.")
        light_stocks(us, client, True)
        return
    n, lamp = y["count"], lambda on: f"<span style='display:inline-block;width:30px;height:30px;border-radius:50%;background:{'#12a838' if on else '#e5383b'}'></span>"
    word = "강해요" if n >= 4 else "보통이에요" if n == 3 else "약해요" if n else "쉬는 중이에요"
    st.markdown(f"<div style='border:1px solid rgba(128,128,128,.35);border-radius:16px;padding:18px 16px;margin-bottom:14px'><div style='font-size:14px;opacity:.8'>{market}, {dots(y['day'])} 종가</div>"
                f"<div style='font-size:24px;font-weight:700;margin:2px 0 12px'>초록 {n}개, {word}</div><div style='display:flex;justify-content:space-between;max-width:320px;text-align:center'>"
                + "".join(f"<div>{lamp(on)}<div style='font-size:12.5px;opacity:.8'>{d}일</div></div>" for d, (on, _) in zip(LIGHT_DAYS, y["each"])) +
                f"</div><div style='font-size:17px;font-weight:700;margin-top:14px'>규칙대로면 주식은 전체의 {n * 20}%, 현금은 {100 - n * 20}%</div></div>", unsafe_allow_html=True)
    mean = sum(x[4] for x in past[-120:]) / 120
    calm = past[-1][4] > mean
    (st.success if calm else st.warning)("**종목을 새로 사도 되는 시장이에요** (120일 평균 위)" if calm else "**종목을 새로 사는 것은 쉬는 시장이에요** (120일 평균 아래)")
    light_stocks(us, client, calm)
    with st.expander("종목 신호등 규칙과 10년 시험 결과"):
        st.markdown("3중 EMA 오실레이터(12일)와 시그널(9일)로 봐요.\n\n1. **사기**: 시장이 120일 평균 위이고, 종목이 막 🟢 초록이 됐을 때 다음 날 아침\n2. **들고 있기**: 🟢 초록이나 🟡 노랑인 동안\n3. **팔기**: 🔴 빨강이 되면 다음 날 아침에 모두\n4. **금액**: 한 종목에 전체의 10분의 1까지\n\n"
                    "한국 큰 종목 2017~2026년 시험: 100번 중 **35번** 이겼고, 이길 때 평균 **+29.5%**, 질 때 **-9.0%**, 1년 평균 **+12%** (시장 +9%), 가장 크게 줄었을 때 **-41%** (시장 -47%). 여러 방법 가운데 좋았던 것을 고른 숫자라 실제로는 이보다 못할 수 있어요."
                    + (" 미국 주식으로는 시험하지 않았어요." if us else ""))
    with st.expander("⭐ 종합 규칙과 10년 시험 결과"):
        st.markdown("신호등의 빠른 신호와 음양의 큰 흐름을 하나로 합쳤어요.\n\n1. **사기**: 시장이 120일 평균 위이고, 신호등이 초록이고, 음양도 켜졌고, **켜진 날 거래량이 앞 20일 평균보다 많고, 주가가 종합선보다 20% 넘게 위가 아닐 때** 다음 날 아침\n2. **팔기**: 신호등이 🔴 빨강이 되면 다음 날 아침에 모두\n3. **금액**: 한 종목에 전체의 10분의 1까지\n\n"
                    "한국 큰 종목 2017~2026년 시험: 100번 중 **41번** 이겼고, 1년 평균 **+18%** (거래량과 과열을 안 보면 +12%, 시장 +9%), 가장 크게 줄었을 때 **-25%** (시장 -47%). 가장 잘된 30번을 빼면 이익이 없었어요. 여러 방법 가운데 고른 숫자라 실제로는 이보다 못할 수 있어요."
                    + (" 미국 주식으로는 시험하지 않았어요." if us else ""))
    st.markdown("**시장 신호등 쓰는 법**\n\n1. 초록 하나에 투자금의 20%씩이에요. 초록 3개면 60%만 주식으로 두어요.\n2. 장이 끝난 뒤 개수가 바뀌었을 때만 다음 날 맞춰요.\n3. 전체에서 주식을 얼마나 둘지 정하는 것이고, 종목은 종목 신호등으로 봐요.")
    if y["log"]:
        st.markdown("**최근에 바뀐 날**\n\n" + "\n".join(f"- {dots(d)}: {a}개 → **{b}개**" for d, a, b in y["log"]))
    with st.expander("지난 시세로 해 본 결과"):
        st.markdown(f"{market} ETF, {dots(y['from'])}부터\n\n| | 이 방법 | 그냥 보유 |\n|---|---|---|\n| 번 비율 | {y['way'][0]:+.0f}% | {y['keep'][0]:+.0f}% |\n| 가장 크게 줄었을 때 | -{y['way'][1]:.0f}% | -{y['keep'][1]:.0f}% |\n\n"
                    "바꿀 때마다 0.1%의 비용을 뺐고, 배당과 현금 이자는 넣지 않았어요. 크게 오르는 해에는 그냥 들고 있는 것보다 덜 벌어요. 앞으로도 같다는 뜻은 아니에요.")
    st.caption("가자는 종가를 지수평균으로 세 번 다듬은 선이고, 올라가면 초록이에요. 장중에는 색이 바뀔 수 있으니 장이 끝난 뒤에 보세요.")

@st.fragment
def eum_tab(us=False):
    me = "ueum" if us else "eum"
    way = st.pills("찾는 방법", ["강한 추세", "신호등", "종합선 돌파", "전체 찾기"] if us else ["강한 추세", "신호등", "종합선 돌파", "신호 기록", "전체 찾기"], default="강한 추세", key=f"{me}_way", label_visibility="collapsed") or "강한 추세"
    if way == "강한 추세":
        strong_view(us)
        return
    if way == "신호등":
        light_view(us)
        return
    if way == "종합선 돌파":
        cross_view(us)
        return
    if way == "신호 기록":
        sign_view()
        return
    with st.expander("지난 5년 검증 (이 방법이 통했는지)"):
        yang_test_many(us, True)
    count = st.slider("조사 종목 수 (거래대금 순)", 50, 200 if us else 300, 100 if us else 150, 50, key=f"{me}_n")
    st.caption(f"검정(음)이 분홍(양) 위에 있는 상승 추세 종목과 눌림목, 검정선을 깬 종목을 찾아요. {count}종목이면 {max(1, round(count * 0.35 / 60))}분쯤 걸려요. 끝날 때까지 화면을 닫지 마세요.")
    if st.button("찾기", key=f"{me}_go", type="primary"):
        client = ready_client()
        if client:
            bar = st.progress(0.0, "종목을 고르는 중...")
            top = (client.us_rank("amount") if us else client.by_amount())[:count]
            rows, fail = [], 0
            for i, x in enumerate(top):
                bar.progress((i + 1) / len(top), f"{x['name']} ({i + 1}/{len(top)})")
                y = eum_state((client.get_us_chart if us else client.get_daily_chart)(x["code"]))
                if y:
                    rows.append({**x, **y})
                else:
                    fail += 1
                time.sleep(0.06)
            bar.empty()
            if not top:
                nothing(client)
            else:
                st.session_state[me] = {"rows": rows, "fail": fail, "time": f"{dt.now(KST):%m월 %d일 %H:%M}"}
    got = st.session_state.get(me)
    if got:
        rows = got["rows"]
        near = lambda v: v is not None and 1 <= v <= 6
        by = lambda k, key: sorted([x for x in rows if x["spot"] in k], key=key)
        new = [x for x in by(("pull", "hold"), lambda x: (x["since"] or 999, x["over"])) if near(x["since"])]
        old = [x for x in by(("pull", "hold"), lambda x: x["over"]) if not near(x["since"])]
        soon = [x for x in by(("wait",), lambda x: -x["gap"]) if x["over"] >= 0 and x["gap"] > -3]
        for x in rows:
            ago = "오래전" if x["since"] is None else "오늘" if x["since"] == 1 else f"{(x['since'] or 1) - 1}일 전"
            x["sub"] = (f"{x['crash'] - 1}일 전에 두 선 아래로" if (x["crash"] or 0) > 1 else "오늘 두 선 아래로") + f", 검정선보다 {x['over']:+.1f}%" if x["spot"] == "crash" else f"{(x['broke'] or 2) - 1}일 전에 검정선 깨짐, 검정선보다 {x['over']:+.1f}%" if x["spot"] == "break" and x["broke"] != 1 else f"오늘 검정선 깨짐, 검정선보다 {x['over']:+.1f}%" if x["spot"] == "break" else (f"{ago} 상승 추세로 바뀜, 검정선보다 {x['over']:+.1f}%" if x["above"] else ("검정과 분홍이 같은 자리" if x["gap"] > -0.05 else f"검정이 분홍까지 {-x['gap']:.1f}% 남음") + f", 주가는 검정선보다 {x['over']:+.1f}%")
        st.markdown(f"**{len(rows)}종목을 조사했어요** ({got['time']})" + (f", 상장한 지 얼마 안 됐거나 차트를 못 받은 {got['fail']}종목은 뺐어요" if got["fail"] else ""))
        for name, part in (("🔴 눌림목 자리 (상승 추세, 검정선 근처)", [x for x in old if x["spot"] == "pull"]), ("🆕 막 상승 추세로 바뀜 (최근 5거래일)", new),
                           ("👀 곧 바뀔 듯 (3% 안쪽)", soon), ("📈 추세 이어가는 중", [x for x in old if x["spot"] == "hold"]),
                           ("⚠️ 검정선 깨짐", by(("break",), lambda x: -x["over"])), ("🔵 두 선 아래로 막 내려옴 (최근 5거래일)", [x for x in by(("crash",), lambda x: x["crash"] or 999) if near(x["crash"])])):
            st.markdown(f"##### {name}: {len(part)}개")
            result_cards(me, part, 30)
        st.caption("눌림목은 최근 3거래일 안에 저가가 검정선 2% 안까지 내려왔고 종가는 검정선 위 5% 안인 종목이에요. 지난 5년으로 확인해 보니 네 번 중 세 번은 손실로 끝났어요. 검정선을 깨면 신호가 깨진 것으로 보세요.")
        if rows:
            csv_button("미국신음양" if us else "신음양", rows, (US_COLS if us else BASE_COLS) + [("eum", "음(검정)"), ("yang", "양(분홍)"), ("text", "상태")])

@st.fragment
def yang_tab(us=False):
    me = "uyang" if us else "yang"
    with st.expander("지난 5년 검증 (이 방법이 통했는지)"):
        yang_test_many(us)
    count = st.slider("조사 종목 수 (거래대금 순)", 50, 200 if us else 300, 100 if us else 150, 50, key=f"{me}_n")
    st.caption(f"양선이 음선을 위로 통과하고 주가가 양선 위에 있는 종목을 찾아요. {count}종목이면 {max(1, round(count * 0.35 / 60))}분쯤 걸려요. 끝날 때까지 화면을 닫지 마세요.")
    if st.button("찾기", key=f"{me}_go", type="primary"):
        client = ready_client()
        if client:
            bar = st.progress(0.0, "종목을 고르는 중...")
            top = (client.us_rank("amount") if us else client.by_amount())[:count]
            rows, fail = [], 0
            for i, x in enumerate(top):
                bar.progress((i + 1) / len(top), f"{x['name']} ({i + 1}/{len(top)})")
                y = yang_state((client.get_us_chart if us else client.get_daily_chart)(x["code"]))
                if y:
                    rows.append({**x, **y})
                else:
                    fail += 1
                time.sleep(0.06)
            bar.empty()
            if not top:
                nothing(client)
            else:
                st.session_state[me] = {"rows": rows, "fail": fail, "time": f"{dt.now(KST):%m월 %d일 %H:%M}"}
    got = st.session_state.get(me)
    if got:
        rows = got["rows"]
        fit = [x for x in rows if x["above"] and x["over"] > 0]
        new = sorted([x for x in fit if x["since"] and x["since"] <= 6], key=lambda x: (x["since"], x["over"]))
        hold = sorted([x for x in fit if not x["since"] or x["since"] > 6], key=lambda x: x["over"])
        soon = sorted([x for x in rows if not x["above"] and x["over"] > 0 and x["gap"] > -3], key=lambda x: -x["gap"])
        for x in rows:
            if x["above"]:
                x["sub"] = ("오래전 통과" if x["since"] is None else "오늘 통과" if x["since"] == 1 else f"{x['since'] - 1}일 전 통과") + f", 양선보다 {x['over']:+.1f}%"
            else:
                x["sub"] = f"양선이 음선까지 {-x['gap']:.1f}% 남음, 주가는 양선보다 {x['over']:+.1f}%"
        st.markdown(f"**{len(rows)}종목을 조사했어요** ({got['time']})" + (f", 상장한 지 얼마 안 됐거나 차트를 못 받은 {got['fail']}종목은 뺐어요" if got["fail"] else ""))
        for name, part in (("막 통과함 (최근 5거래일)", new), ("곧 통과할 듯 (3% 안쪽)", soon), ("조건 유지 중 (양선에 가까운 순)", hold)):
            st.markdown(f"##### {name}: {len(part)}개")
            result_cards(me, part, 30)
        st.caption("양선에서 많이 떨어진 종목은 이미 많이 오른 거예요. 옆으로 기는 장에서는 가짜 신호가 많으니, 주가가 양선 아래로 내려오면 신호가 깨진 것으로 보세요.")
        if rows:
            csv_button("미국양선음선" if us else "양선음선", rows, (US_COLS if us else BASE_COLS) + [("yang", "양선"), ("eum", "음선"), ("text", "상태")])

@st.fragment
def amount_tab(us=False):
    me = "uamt" if us else "amt"
    low = st.slider("거래대금 기준 (억 달러)", 1, 50, 5, key="uamt_min") if us else st.slider("거래대금 기준 (억)", 100, 3000, 500, 100, key="amt_min")
    if st.button("찾기", key=f"{me}_go", type="primary"):
        client = ready_client()
        if client:
            bar = st.progress(0.0, "거래대금을 확인하는 중...")
            top = client.us_rank("amount", bar.progress) if us else client.by_amount(lambda v: bar.progress(min(v, 1.0), "거래대금을 확인하는 중..."))
            bar.empty()
            if top:
                st.session_state[me] = {"rows": top, "time": f"{dt.now(KST):%m월 %d일 %H:%M}"}
            else:
                nothing(client)
    got = st.session_state.get(me)
    if got:
        rows = [x for x in got["rows"] if x["amount"] >= low * 1e8]
        st.markdown(f"**{low:,}억{' 달러' if us else ''} 넘게 거래된 종목 {len(rows)}개** ({got['time']})")
        for x in rows:
            x["sub"] = f"거래대금 {trade_amount(x)}"
        result_cards(me, rows)
        if rows:
            csv_button("미국거래대금" if us else "거래대금", rows, US_COLS if us else BASE_COLS)

@st.cache_data(ttl=30, show_spinner="많이 보는 종목을 확인하는 중...")
def hot_list(us):
    """([(코드, 이름)] 1위부터, 조회 순위를 못 받은 까닭). 하나도 없으면 오류를 내서 기억하지 않음"""
    client = get_kis_client()
    if not us:
        codes, why = client.hot_codes() if client.authenticate() else ([], "인증 실패")
        if codes:
            try:
                names = {v: k for k, v in load_codes().items()}
            except Exception:
                names = {}
            return [(c, names.get(c, c)) for c in codes], ""
        top = client.top_amount()  # 조회 순위 대신 거래대금 순위
        if not top:
            raise ValueError(why)
        return top, why
    data = requests.get("https://query1.finance.yahoo.com/v1/finance/trending/US?count=50", timeout=8, headers={"User-Agent": "Mozilla/5.0"}).json()
    known, out = load_us_codes(), []
    for x in data["finance"]["result"][0]["quotes"]:
        sym = x["symbol"].replace("-", "/")
        if sym in known:  # 지수, 코인, 다른 나라 종목은 뺌
            out.append((f"US:{known[sym][0]}:{sym}", known[sym][1]))
    out = list(dict.fromkeys(out))
    if not out:
        raise ValueError("no data")
    return out[:20], ""

@st.fragment(run_every=15)
def hot_tab(us=False):
    where = "uhot" if us else "hot"
    try:
        top, why = hot_list(us)
    except Exception as e:
        st.warning(f"지금은 순위를 받지 못했어요. 잠시 뒤 저절로 다시 해요. ({str(e)[:200] or type(e).__name__})")
        return
    if why:
        st.warning(f"조회 순위를 받지 못해서, 지금 거래대금이 많은 종목을 대신 보여드려요. (까닭: {why[:200]})")
    prices = live_prices(tuple(sorted(c for c, _ in top)), where) or {}
    rows = []
    for i, (code, name) in enumerate(top, 1):
        p = prices.get(code, (None, 0))[0]
        rows.append({"code": code, "name": f"{i}. {name}", "price": p["price"] if p else 0, "pct": p["pct"] if p else 0, "sub": code.split(":")[-1] if p else "시세를 다시 받는 중이에요", "none": not p})
    st.caption(f"{'야후 파이낸스에서 지금 많이 찾는 미국 종목' if us else '한국투자증권에서 지금 거래대금이 많은 종목' if why else '한국투자증권에서 지금 많이 조회하는 종목'} 1~{len(rows)}위예요. {dt.now(KST):%H:%M:%S}, 저절로 새로 고쳐요.")
    result_cards(where, rows)

def pick_acc(rows, acc=""):
    """증권사와 계좌를 목록에서 고름. 목록에 없으면 새로 적을 수 있음"""
    def choose(col, label, options, value, hint):
        options = options + ([value] if value and value not in options else [])
        args = dict(index=options.index(value) if value else None, placeholder=hint)
        try:
            return col.selectbox(label, options, accept_new_options=True, **args) or ""
        except TypeError:  # 옛날 Streamlit
            return col.selectbox(label, options, **args) or ""
    broker, name = split_acc(acc)
    used = [split_acc(a) for a in [x["acc"] for x in rows if x["acc"]] + made_accs(False) + made_accs(True)]
    mine = list(dict.fromkeys(b for b, _ in used if b))  # 쓰고 있는 증권사를 맨 위에
    own = list(dict.fromkeys(acc_label(n) for _, n in used if n))  # 직접 정한 이름을 맨 위에
    names = own + [n for n in ACCOUNTS if n not in own]
    c1, c2 = st.columns(2)
    broker = choose(c1, "증권사", mine + [b for b in BROKERS if b not in mine], broker, "증권사를 골라요")
    name = choose(c2, "계좌 (이름을 적어도 돼요)", names, acc_label(name) if name else "" if acc else "일반", "고르거나 이름을 적어요")
    return broker, clean_name(broker, name)

def totals(rows):
    ok = [r for r in rows if r["p"]]
    return (ok, sum(r["qty"] * r["avg"] for r in ok), sum(r["qty"] * r["p"]["price"] for r in ok),
            sum(r["qty"] * r["p"]["diff"] for r in ok))

def idle_accs(rows, money, broker=None):
    """종목은 다 팔고 돈만 남은 계좌들"""
    have = {r["acc"] for r in rows}
    return {a for a, v in money.items() if a not in have and any(v) and (not broker or split_acc(a)[0] == broker)}

def principal(rows, money, idle=()):
    """(투자금액, 추가 투입금액, 예수금 합계, 총 매입을 투자금액으로 친 계좌 수). 아무것도 안 적은 계좌는 총 매입이 투자금액"""
    accs, left = {r["acc"] for r in rows} | set(idle), cash_left(rows, money)
    auto = {a for a in accs if not sum(money.get(a, [0, 0])[:2])}
    base = sum(round(sum(r["qty"] * r["avg"] for r in rows if r["acc"] == a)) if a in auto else money[a][0] for a in accs)
    return base, sum(money[a][1] for a in accs - auto), sum(max(left[a] or 0, 0) for a in accs), len(auto)

# 자산노트로 보내기: 합계 네 개만 오빠 구글 드라이브의 '자산노트 주식합계' 시트에 적음 (종목이나 계좌는 보내지 않음)
NOTE_URL = str(st.secrets.get("NOTE_URL", "")).strip()
if re.fullmatch(r"AKfy[\w-]{40,}", NOTE_URL):  # 배포 ID만 넣은 경우
    NOTE_URL = f"https://script.google.com/macros/s/{NOTE_URL}/exec"

@st.cache_resource
def note_box():
    return {"key": "", "sent": 0.0, "tried": 0.0, "at": "", "err": "", "lock": threading.Lock()}

def note_text(rows, money, got):
    """자산노트에 넣을 전체 합계 글. 시세를 다 받지 못했으면 빈 글"""
    ok, cost, value, _ = totals(rows)
    if len(ok) < len(rows):
        return ""
    base, extra, _, _ = principal(rows, money, idle_accs(rows, money))
    return (f"자산노트 주식 / 투자금액 {f'{base + extra:,.0f}' if base + extra else '미입력'} / 총매입 {cost:,.0f} / 총평가 {value:,.0f}"
            f" / 총손익 {value - cost:+,.0f} / {dt.fromtimestamp(got, KST):%Y-%m-%d %H:%M}")

def send_note(text):
    """숫자가 바뀌면 1분에 한 번까지, 그대로면 10분에 한 번 보냄. 화면은 기다리지 않음"""
    box, now = note_box(), time.time()
    if not NOTE_URL or not text:
        return
    key = text.rsplit(" / ", 1)[0]
    with box["lock"]:
        if now - box["tried"] < 60 or (key == box["key"] and now - box["sent"] < 600):
            return
        box["tried"] = now
    def work():
        try:
            if not re.match(r"https://script\.google\.com/macros/.+/exec$", NOTE_URL):
                raise ValueError("NOTE_URL은 https://script.google.com 으로 시작하고 /exec 로 끝나야 해요.")
            res = requests.post(NOTE_URL, data=text.encode(), headers={"Content-Type": "text/plain; charset=utf-8"}, timeout=30)
            if res.text.strip() != "ok":
                raise ValueError("구글 쪽에서 받지 못했어요. 배포할 때 액세스 권한을 '모든 사용자'로 골랐는지 봐 주세요.")
            box.update(key=key, sent=time.time(), at=f"{dt.now(KST):%H:%M}", err="")
        except ValueError as e:
            box["err"] = str(e)
        except Exception:
            box["err"] = "구글에 연결하지 못했어요. 1분 뒤 다시 보내요."
    threading.Thread(target=work, daemon=True).start()

@st.cache_resource
def keep_note(url):
    """화면을 닫아도 앱이 깨어 있는 동안 장중 3분마다 보냄"""
    me = sys._note_run = object()  # 코드를 새로 올리면 옛날 것은 멈춤
    def work():
        first = True  # 처음 한 번은 장이 끝났어도 보냄. 관심종목만 보고 닫아도 자산노트에 합계가 가게
        while getattr(sys, "_note_run", None) is me:
            time.sleep(5 if first else 180)
            try:
                if (first or market_open()) and getattr(sys, "_note_run", None) is me:
                    rows = [dict(r) for r in load_rows()[0]]
                    prices = live_prices(tuple(sorted({r["code"] for r in rows if r["code"]}))) or {}
                    for r in rows:
                        r["p"] = prices.get(r["code"], (None, 0))[0]
                    if rows and prices:
                        send_note(note_text(rows, load_money(), max(t for _, t in prices.values())))
            except Exception:
                pass
            first = False
    threading.Thread(target=work, daemon=True).start()
    return True

def fold_sum():
    st.session_state["sum_fold"] = not st.session_state.get("sum_fold", False)

@st.fragment(run_every=5 if market_open() else 60)
def show_live():
    try:
        rows, bad = load_rows()
    except StoreError as e:
        st.error(str(e))
        return
    if bad:
        st.warning("읽지 못한 줄이 있어요: " + " / ".join(bad))
    if not rows:
        st.info("아직 종목이 없어요. 위의 '증권사 추가'에서 증권사를 고르고, 생긴 이름을 눌러 종목을 넣어 주세요.")
        if GIST_TOKEN:
            empty_heads(False, [])
        return
    money = load_money()
    prices = live_prices(tuple(sorted({r["code"] for r in rows if r["code"]})))
    if prices is None:
        st.error("한국투자증권 인증에 실패했어요. 1분 뒤 저절로 다시 시도해요. 계속되면 APP_KEY와 APP_SECRET을 확인해 주세요.")
        time.sleep(1)
        return
    got = max((t for _, t in prices.values()), default=time.time())  # 시세를 받은 시각
    for r in rows:
        r["p"] = prices.get(r["code"], (None, 0))[0]
    for i, r in enumerate(rows):
        r["i"] = i
        r["broker"], r["account"] = split_acc(r["acc"])
        r["broker"] = r["broker"] or "증권사 미기재"
    # 자산노트에 붙여넣을 전체 합계. 시세를 다 받았을 때만 (고른 증권사와 상관없이 전체)
    text = note_text(rows, money, got)
    send_note(text)
    st.markdown(f"<span class='for-note' style='display:none'>{text}</span>", unsafe_allow_html=True)
    whole, idle = rows, idle_accs(rows, money)
    # 증권사 고르기, 한 증권사에 계좌가 여럿이면 계좌도 고르기
    by, brokers, merged = "broker", sorted({r["broker"] for r in rows}), False
    if len(brokers) > 1:
        pick = st.pills("증권사", ["종합", "전체"] + brokers, default="전체", key="pick_broker", label_visibility="collapsed")
        merged = pick == "종합"
        if pick in brokers:
            rows, idle = [r for r in rows if r["broker"] == pick], idle_accs(whole, money, pick)
    if len({r["broker"] for r in rows}) == 1:
        by, names = "account", sorted({r["account"] for r in rows})
        if len(names) > 1:
            pick = st.pills("계좌", [""] + names, default="", key="pick_acc", label_visibility="collapsed",
                            format_func=lambda n: acc_label(n) if n else "모든 계좌")
            if pick:
                rows, idle = [r for r in rows if r["account"] == pick], set()
    ok, cost, value, today = totals(rows)
    profit = value - cost
    if ok:
        prev = value - today
        base, extra, cash, empty = principal(rows, money, idle)
        put = f"{base + extra:,.0f}" if base + extra else "미입력"
        note = " · ".join(([f"추가 {extra:,.0f} 포함"] if extra else []) + (["총 매입으로 자동 계산" if empty == len({r["acc"] for r in rows} | idle) else f"{empty}개 계좌는 총 매입으로 계산"] if empty else []))
        folded = st.session_state.get("sum_fold", False)
        left = {a: v for a, v in cash_left(rows, money).items() if a in {r["acc"] for r in rows} | idle}
        known = any(v is not None for v in left.values())
        hint = ("적으면 투자금액에 더해져요" if not known else "투자금액보다 많이 샀어요. 실제 금액을 적어 주세요"
                if any((v or 0) < 0 for v in left.values()) else "자동 계산")
        # 보정값 = 손절, 익절처럼 이미 확정된 손익. 투자금액을 적은 계좌만
        fixed = sum(money[a][3] for a in left if a in money and money[a][0] + money[a][1])
        if fixed and hint == "자동 계산":
            hint = f"확정손익 {fixed:+,.0f} 반영"
        took = sum(money[a][2] for a in left if a in money)
        real = value + cash + took - base - extra  # 판 손익까지 모두: 지금 가진 것 + 인출한 돈 - 넣은 돈
        def cell(label, value, sub="", v=0, big=False):  # big: 이름을 총 손익처럼 굵게
            return (f"<div style='flex:1 1 0;min-width:0;padding:9px 12px'><div style='display:flex;flex-wrap:wrap;justify-content:space-between;align-items:baseline;gap:0 8px'>"
                    f"<span style='white-space:nowrap;{'font-size:17px;font-weight:700' if big else 'font-size:15px;opacity:.75'}'>{label}</span>"
                    f"<b style='font-size:clamp(16px,4.4vw,21px);margin-left:auto;white-space:nowrap;color:{color(v) if v else 'inherit'}'>{value}</b></div>"
                    f"<div style='font-size:12px;text-align:right;min-height:18px;color:{color(v)}'>{sub}</div></div>")
        def pair(x, y):
            return f"<div style='display:flex;border-top:1px solid #94a3b833'>{x}<div style='width:1px;background:#94a3b833'></div>{y}</div>"
        table = "" if folded else (
            pair(cell("투자금액", put, note, big=True), cell("총 매입", f"{cost:,.0f}"))
            + pair(cell("추정자산", f"{value + cash:,.0f}", "총 평가 + 예수금", big=True), cell("총 평가", f"{value:,.0f}", f"{len({r['code'] for r in ok}) if merged else len(ok)}종목"))
            + pair(cell("오늘의 변동", f"{today:+,.0f}", f"{today / prev * 100:+.2f}%" if prev else "", today), cell("예수금", f"{cash:,.0f}" if known else "미입력", hint))
            + (pair(cell("원금 대비", f"{real:+,.0f}", (f"{real / (base + extra) * 100:+.2f}% · " if base + extra else "") + "판 손익 포함", real, big=True),
                    cell("인출", f"{took:,.0f}" if took else "없음", "손실로 치지 않아요" if took else "")) if known else ""))
        with keyed("card_sum"):
            st.markdown("<div style='border:1px solid #94a3b855;border-radius:12px;overflow:hidden'>"
                        "<div style='display:grid;grid-template-columns:1fr auto 1fr;align-items:baseline;gap:8px;padding:12px'><b style='font-size:17px;white-space:nowrap'>총 손익</b>"
                        f"<div style='display:flex;flex-wrap:wrap;justify-content:center;align-items:baseline;gap:0 10px'><b style='font-size:clamp(20px,6vw,28px);white-space:nowrap;color:{color(profit)}'>{profit:+,.0f}원</b>"
                        f"<span style='font-size:clamp(14px,4vw,18px);white-space:nowrap;color:{color(profit)}'>{profit / cost * 100:+.2f}%</span></div>"
                        f"<span style='opacity:.6;text-align:right'>{'﹀' if folded else '︿'}</span></div>{table}</div>", unsafe_allow_html=True)
            st.button("합계 접기", key="sum_go", on_click=fold_sum)
    groups = {}
    for r in rows:
        groups.setdefault(r[by], []).append(r)
    order = sorted(groups, key=lambda a: -totals(groups[a])[2])
    last = None
    shown = [x for a in order for x in sorted(groups[a], key=lambda r: -(r["qty"] * r["p"]["price"] if r["p"] else 0))]
    if merged:  # 종합: 증권사와 상관없이 같은 종목을 하나로 더해서, 산 금액이 큰 순으로
        both = {}
        for r in rows:
            y = both.setdefault(r["code"] or r["name"], {**r, "qty": 0, "spent": 0.0, "i": f"all_{r['code'] or r['i']}"})
            y["qty"], y["spent"] = y["qty"] + r["qty"], y["spent"] + r["qty"] * r["avg"]
        for y in both.values():
            y["avg"] = y["spent"] / y["qty"] if y["qty"] else 0
        shown, spent = sorted(both.values(), key=lambda y: -y["spent"]), sum(y["spent"] for y in both.values())
        st.markdown(f"**{len(shown)}종목** · 산 금액이 큰 순서예요. %는 전체에서 차지하는 비중이에요.")
    for r in shown:
        if not merged and r[by] != last:  # 증권사나 계좌마다 제목과 소계
            last = r[by]
            title = last if by == "broker" else f"{r['broker']} {acc_label(last)}"
            good, c, v, _ = totals(groups[last])
            gain = v - c
            base, extra, cash, _ = principal(groups[last], money)
            line = "<div style='flex-basis:100%;display:flex;flex-wrap:wrap;justify-content:space-between;gap:0 10px;font-size:13px;opacity:.8'><span>{}</span><span>{}</span></div>"
            more = (line.format((f"투자금액 {base + extra:,.0f}원" if base + extra else "투자금액 미입력") + f" · 총 매입 {c:,.0f}원", "")
                    + line.format(f"예수금 {cash:,.0f}원", f"추정자산 {v + cash:,.0f}원")) if len(groups) > 1 else ""
            took = sum(money[a][2] for a in {r["acc"] for r in groups[last]} if a in money)
            real = v + cash + took - base - extra
            if more and (took or round(real - gain)):  # 판 손익이나 인출한 돈이 있을 때만
                more += line.format(f"원금 대비 <b style='color:{color(real)}'>{real:+,.0f}원</b>", f"인출 {took:,.0f}원" if took else "")
            # 묶음이 하나면 위 합계와 같은 숫자라 이름만
            sums = (f"<span style='font-size:15px;margin-left:auto'>{v:,.0f}원 <b style='color:{color(gain)}'>{gain:+,.0f}원"
                    + (f" ({gain / c * 100:+.1f}%)" if c else "") + "</b></span>") if len(groups) > 1 else ""
            acc_head(False, r["acc"], title, sums, more)
        name = html.escape(r["name"])
        info = f"{r['qty']:,.0f}주, 평균 {r['avg']:,.0f}원" + ("" if merged else f", {html.escape(acc_label(r['account']))}" if by == "broker" else "")
        if r["p"]:
            p, g = r["p"], (r["p"]["price"] - r["avg"]) * r["qty"]
            right = (f"<div style='font-size:20px;font-weight:700'>{p['price']:,.0f}원 "
                     f"<span style='font-size:14px;color:{color(p['pct'])}'>{p['pct']:+.2f}%</span></div>"
                     f"<div style='font-size:15px;font-weight:600;color:{color(g)}'>{g:+,.0f}원 ({(p['price'] / r['avg'] - 1) * 100:+.1f}%)</div>")
        else:
            right = "<div style='color:#94a3b8'>" + ("시세를 못 받았어요" if r["code"] else "종목코드를 적어 주세요") + "</div>"
        # 종목마다 총 매입과 총 평가
        sums = (f"<div style='flex-basis:100%;display:flex;flex-wrap:wrap;justify-content:space-between;gap:0 10px;font-size:14px'>"
                f"<span><span style='opacity:.65'>총 매입</span> <b>{r['qty'] * r['avg']:,.0f}원</b>{f" <span style='opacity:.65'>{r['spent'] / spent * 100:.1f}%</span>" if merged and spent else ''}</span>"
                + (f"<span><span style='opacity:.65'>총 평가</span> <b>{r['qty'] * r['p']['price']:,.0f}원</b></span>" if r["p"] else "") + "</div>")
        card = (f"<div style='display:flex;flex-wrap:wrap;justify-content:space-between;gap:4px 8px;padding:10px 2px'>"
                  f"<div><div style='font-size:17px;font-weight:700'>{name} <span style='font-size:13px;opacity:.6'>차트 ›</span></div><div style='font-size:13px;opacity:.85'>{sector_tag(r["code"])}{info}</div></div>"
                  f"<div style='text-align:right;margin-left:auto'>{right}</div>{sums}</div>")
        try:
            place = st.container(key=f"card_{r['i']}")
        except TypeError:  # 옛날 Streamlit
            place = st.container()
        with place:
            st.markdown(card, unsafe_allow_html=True)
            if st.button(f"{r['name']} 차트", key=f"pick_{r['i']}") and r["code"]:
                flat_row = lambda y: {**y, "price": y["p"] and y["p"]["price"], "pct": y["p"] and y["p"]["pct"]}
                every = [flat_row(y) for y in shown]
                solo_open(every[shown.index(r)], "my", every)
    if GIST_TOKEN and not merged:
        empty_heads(False, whole, rows[0]["broker"] if len({x["broker"] for x in rows}) == 1 and by == "account" else None)
    miss = len(rows) - len(ok)
    st.caption(f"{dt.fromtimestamp(got, KST):%m월 %d일 %H:%M:%S} 기준, " + ("5초마다 새로 고침" if market_open() else "장이 닫혀 1분마다 새로 고침")
               + (f", 시세가 없는 {miss}종목은 합계에서 뺐어요" if miss else "") + ". 수수료와 세금은 빼지 않은 금액이에요."
               + (f" 자산노트로 {note_box()['at']}에 보냈어요." if NOTE_URL and note_box()["at"] else ""))
    if NOTE_URL and note_box()["err"]:
        st.warning("자산노트로 보내지 못했어요. " + note_box()["err"])

@st.cache_resource
def fail_box():
    return {"n": 0, "until": 0.0}

def scramble(text, salt):
    """비밀번호를 원래 글자를 알 수 없게 바꿈"""
    return hashlib.scrypt(text.encode(), salt=salt, n=2 ** 14, r=8, p=1, dklen=32).hex()

def saved_password():
    """앱에서 바꾼 비밀번호 {salt, hash, base}. 없으면 None.
    base는 바꿀 때의 MY_PASSWORD 흔적. Secrets의 MY_PASSWORD를 새로 적으면 그쪽을 따름(잊어버렸을 때)"""
    if not GIST_TOKEN:
        return None
    gid = next((g["id"] for g in _github("GET", "/gists?per_page=100") if g.get("description") == GIST_NAME), None)
    file = _github("GET", f"/gists/{gid}")["files"].get("pw.txt") if gid else None
    if not file:
        return None
    try:
        pw = json.loads(_box().decrypt(file["content"].encode()))
    except StoreError:
        raise
    except Exception:  # APP_SECRET을 바꾼 경우. Secrets는 주인만 바꿀 수 있음
        return None
    return pw if hmac.compare_digest(pw["base"], scramble(MY_PASSWORD, bytes.fromhex(pw["salt"]))) else None

def check_password(typed):
    """맞으면 True. 틀리면 이유를 보여 주고 False. 5번 틀릴 때마다 1분 잠금"""
    fail = fail_box()
    if time.time() < fail["until"]:
        st.error("여러 번 틀려서 잠시 잠갔어요. 1분 뒤에 다시 해 주세요.")
        return False
    try:
        pw = saved_password()
    except StoreError as e:
        st.error(str(e))
        return False
    if hmac.compare_digest(scramble(typed, bytes.fromhex(pw["salt"])), pw["hash"]) if pw else hmac.compare_digest(typed.encode(), MY_PASSWORD.encode()):
        fail["n"] = 0
        return True
    fail["n"] += 1
    if fail["n"] % 5 == 0:
        fail["until"] = time.time() + 60
    st.error("비밀번호가 달라요.")
    return False

@st.cache_resource
def login_box():
    return {"round": 1}  # 비밀번호를 바꾸면 올라가서 다른 기기는 다시 로그인

@st.fragment
def change_password():
    if not GIST_TOKEN:
        return
    if st.session_state.pop("pw_said", None):
        st.success("비밀번호를 바꿨어요. 다음부터 새 비밀번호로 들어오세요. 다른 기기는 다시 로그인해야 해요.")
    with st.expander("🔒 비밀번호 바꾸기"):
        with st.form(f"pw_{st.session_state.get('pw_no', 0)}", border=False):
            now = st.text_input("지금 비밀번호", type="password", autocomplete="current-password")
            new = st.text_input("새 비밀번호 (6자 이상)", type="password", autocomplete="new-password")
            again = st.text_input("새 비밀번호 한 번 더", type="password", autocomplete="new-password")
            go = st.form_submit_button("비밀번호 바꾸기", type="primary", use_container_width=True)
        st.caption("잊어버리면 Streamlit의 Secrets에서 MY_PASSWORD를 지금과 다른 글자로 바꿔 주세요. 그 비밀번호로 들어올 수 있어요.")
        if not go:
            return
        if len(new) < 6:
            st.error("새 비밀번호는 6자 이상으로 적어 주세요.")
        elif new != again:
            st.error("새 비밀번호 두 개가 서로 달라요.")
        elif new == now:
            st.error("지금 비밀번호와 다른 것으로 적어 주세요.")
        elif check_password(now):
            salt = os.urandom(16)
            pw = {"salt": salt.hex(), "hash": scramble(new, salt), "base": scramble(MY_PASSWORD, salt)}
            try:
                if not store_state()["id"]:
                    save_rows(load_rows()[0])
                _github("PATCH", f"/gists/{store_state()['id']}", json={"files": {"pw.txt": {"content": _box().encrypt(json.dumps(pw).encode()).decode()}, "face.txt": {"content": face_text([])}}})
                face_box().update(list=[], stay=[], picked=False, time=time.time())
            except StoreError as e:
                st.error(str(e))
                return
            login_box()["round"] += 1
            st.session_state.update(my_ok=login_box()["round"], pw_no=st.session_state.get("pw_no", 0) + 1, pw_said=True)
            st.rerun(scope="fragment")

# 얼굴인식(패스키): 얼굴은 휴대폰 안에서만 확인하고, 앱에는 휴대폰이 만든 공개 열쇠만 암호로 저장함
@st.cache_resource
def face_box():
    return {"list": None, "stay": [], "picked": False, "time": 0.0}

def face_list():
    """등록한 기기들 [{id, key, origin, day}]. 비밀번호를 바꾸거나 Secrets의 MY_PASSWORD를 새로 적으면 모두 지워짐"""
    box = face_box()
    if box["list"] is None or time.time() - box["time"] > 600:
        gid = store_state()["id"] or next((g["id"] for g in _github("GET", "/gists?per_page=100") if g.get("description") == GIST_NAME), None)
        file = _github("GET", f"/gists/{gid}")["files"].get("face.txt") if gid else None
        out = {}
        if file:
            try:
                got = json.loads(_box().decrypt(file["content"].encode()))
                if hmac.compare_digest(got["base"], scramble(MY_PASSWORD, bytes.fromhex(got["salt"]))):
                    out = got
            except Exception:
                out = {}
        box.update(list=out.get("list", []), stay=out.get("stay", []), picked=out.get("picked", False), time=time.time())
    return box["list"]

def face_text(items, stay=(), picked=False):
    salt = os.urandom(16)
    return _box().encrypt(json.dumps({"salt": salt.hex(), "base": scramble(MY_PASSWORD, salt), "list": items, "stay": list(stay), "picked": picked}).encode()).decode()

def face_save(items=None, stay=None):
    face_list()  # 다른 곳에서 바꾼 것이 있으면 함께 남김
    box = face_box()
    items = box["list"] if items is None else items
    stay = [x for x in (box["stay"] if stay is None else stay) if x["until"] > time.time()][-10:]
    if not store_state()["id"]:
        save_rows(load_rows()[0])
    _github("PATCH", f"/gists/{store_state()['id']}", json={"files": {"face.txt": {"content": face_text(items, stay, True)}}})
    box.update(list=items, stay=stay, picked=True, time=time.time())

# 30일 자동 로그인: 이 기기에만 긴 열쇠를 두고, 앱에는 그 열쇠의 흔적(되돌릴 수 없음)과 끝나는 날만 저장함
STAY_DAYS = 30

def stay_ok(token):
    face_list()
    mark = hashlib.sha256(str(token).encode()).hexdigest()
    return next((mark for x in face_box()["stay"] if hmac.compare_digest(x["h"], mark) and x["until"] > time.time()), "")

def device_write():
    """고른 방법을 이 기기에 적어 둠"""
    todo = st.session_state.get("device")
    if todo:
        with keyed("face_js_write"):
            frame("<script>try{const s=parent.localStorage;" + "".join(
                f"s.removeItem('{k}');" if v is None else f"s.setItem('{k}',{json.dumps(v)});" for k, v in todo.items()) + "}catch(x){}</script>", 1)

def b64(text):
    return base64.urlsafe_b64decode(text + "=" * (-len(text) % 4))

def face_common(got, kind, challenge):
    """휴대폰이 보낸 답이 이번에 낸 문제의 답인지, 얼굴이나 지문을 정말 확인했는지. 맞으면 앱 주소"""
    client, auth = json.loads(b64(got["client"])), b64(got["auth"])
    host = urllib.parse.urlparse(client["origin"]).hostname or ""
    ok = (client["type"] == kind and hmac.compare_digest(client["challenge"].rstrip("="), challenge)
          and hmac.compare_digest(auth[:32], hashlib.sha256(host.encode()).digest()) and auth[32] & 5 == 5)
    return client["origin"] if ok else ""

def face_new(got, challenge):
    """등록: 저장할 내용"""
    from cryptography.hazmat.primitives import serialization
    origin = face_common(got, "webauthn.create", challenge)
    if not origin:
        return None
    serialization.load_der_public_key(b64(got["key"]))  # 못 읽는 열쇠면 오류
    return {"id": got["id"], "key": got["key"], "origin": origin, "day": f"{dt.now(KST):%Y.%m.%d}"}

def face_ok(got, challenge):
    """로그인: 등록한 기기의 열쇠로 만든 서명인지"""
    from cryptography.hazmat.primitives import hashes, serialization
    from cryptography.hazmat.primitives.asymmetric import ec, padding
    mine = next((x for x in face_list() if hmac.compare_digest(x["id"].encode(), str(got["id"]).encode())), None)
    if not mine or face_common(got, "webauthn.get", challenge) != mine["origin"]:
        return False
    key, data = serialization.load_der_public_key(b64(mine["key"])), b64(got["auth"]) + hashlib.sha256(b64(got["client"])).digest()
    try:
        if isinstance(key, ec.EllipticCurvePublicKey):
            key.verify(b64(got["sign"]), data, ec.ECDSA(hashes.SHA256()))
        else:
            key.verify(b64(got["sign"]), data, padding.PKCS1v15(), hashes.SHA256())
        return True
    except Exception:
        return False

FACE_PAGE = r"""<!doctype html><meta charset="utf-8"><script>
const W=parent,D=W.document,NEW=__NEW__,FORCE=__FORCE__,DROP=__DROP__,CH='__CH__',IDS=__IDS__,WH='__WH__';
const un=t=>Uint8Array.from(atob(t.replace(/-/g,'+').replace(/_/g,'/')),c=>c.charCodeAt(0)),en=b=>btoa(String.fromCharCode(...new Uint8Array(b))).replace(/\+/g,'-').replace(/\//g,'_').replace(/=+$/,'');
function send(o){const i=D.querySelector('[class*="st-key-face_in_'+WH+'"] input');if(!i)return;Object.getOwnPropertyDescriptor(W.HTMLInputElement.prototype,'value').set.call(i,JSON.stringify(o));i.dispatchEvent(new W.Event('input',{bubbles:true}));
  setTimeout(()=>{for(const t of ['keydown','keypress','keyup'])i.dispatchEvent(new W.KeyboardEvent(t,{key:'Enter',code:'Enter',keyCode:13,which:13,charCode:13,bubbles:true}));i.dispatchEvent(new W.FocusEvent('focusout',{bubbles:true}))},80)}
let busy=false,stop=null,turn=0;
const LS=(k,v)=>{try{if(v===undefined)return W.localStorage.getItem(k);v===null?W.localStorage.removeItem(k):W.localStorage.setItem(k,v)}catch(x){}return null},mark=id=>{if(NEW||LS('face')!=='0')LS('face','1');LS('fid',id);W.__faceStop=false};if(DROP)LS('stay',null);
function go(e){const self=!e;if(e){e.preventDefault();e.stopImmediatePropagation()}if(busy){if(self||!stop)return;stop.abort()}if(!W.PublicKeyCredential||!W.navigator.credentials){if(!self)send({ch:CH,err:'none'});return}if(NEW&&!FORCE&&IDS.includes(LS('fid'))){send({ch:CH,have:1});return}busy=true;const my=++turn;stop=self?new W.AbortController():null;
  const ids=IDS.map(x=>({type:'public-key',id:un(x)})),p=NEW?W.navigator.credentials.create({publicKey:{challenge:un(CH),rp:{name:'내 주식'},user:{id:W.crypto.getRandomValues(new Uint8Array(16)),name:'내 주식',displayName:'내 주식'},pubKeyCredParams:[{type:'public-key',alg:-7},{type:'public-key',alg:-257}],authenticatorSelection:{authenticatorAttachment:'platform',residentKey:'preferred',userVerification:'required'},attestation:'none',timeout:90000}})
    :W.navigator.credentials.get({...(stop?{signal:stop.signal}:{}),publicKey:{challenge:un(CH),allowCredentials:ids,userVerification:'required',timeout:90000}});
  p.then(c=>{mark(en(c.rawId));const r=c.response;send(NEW?{ch:CH,id:en(c.rawId),client:en(r.clientDataJSON),auth:en(r.getAuthenticatorData()),key:en(r.getPublicKey())}:{ch:CH,id:en(c.rawId),client:en(r.clientDataJSON),auth:en(r.authenticatorData),sign:en(r.signature)})}).catch(x=>{if(self)W.__faceStop=true;else send({ch:CH,err:x.name||'x'})}).finally(()=>{if(my===turn){busy=false;stop=null}})}
// 화면이 새로 그려지면 단추도 바뀌므로 계속 이어 붙임
function bind(){const b=D.querySelector('[class*="st-key-face_go_'+WH+'"] button');if(b&&b.__face!==go){if(b.__face)b.removeEventListener('click',b.__face,true);b.__face=go;b.addEventListener('click',go,true)}}
// 이 기기에서 등록했거나 써 본 적이 있으면 화면이 열릴 때 저절로 한 번 물어봄
let asked=NEW;
function self(){if(asked||D.visibilityState!=='visible')return;const i=D.querySelector('[class*="st-key-face_in_'+WH+'"] input');if(!i||!i.offsetParent)return;const t=LS('stay');if(t){asked=true;send({ch:CH,stay:t});return}
  const b=D.querySelector('[class*="st-key-face_go_'+WH+'"] button');if(!b)return;asked=true;if(!W.__faceStop&&LS('face')==='1')go()}
bind();setInterval(()=>{bind();self()},250);
</script>"""

FACE_SAY = {"none": "이 창에서는 얼굴인식을 쓸 수 없어요. 아래쪽 나침반 모양을 눌러 사파리에서 열어 주세요.",
            "NotAllowedError": "얼굴인식이 안 됐어요. 비밀번호로 연 다음, 위쪽 단추로 다시 등록할 수 있어요.",
            "InvalidStateError": "얼굴인식을 하지 못했어요. 다시 눌러 주세요."}

def face_button(where, label, new, main=False, force=False):
    """얼굴인식 단추. 휴대폰이 답을 보내오면 그 답을, 아니면 None. 문제(challenge)는 한 번만 씀"""
    no = st.session_state.setdefault(f"face_no_{where}", 0)
    challenge = st.session_state.setdefault(f"face_ch_{where}", base64.urlsafe_b64encode(os.urandom(32)).decode().rstrip("="))
    if label:
        with keyed(f"face_go_{where}"):
            st.button(label, key=f"face_b_{where}", type="primary" if main else "secondary", use_container_width=True)
    with keyed(f"face_in_{where}"):
        raw = st.text_input("얼굴인식 답", key=f"face_t_{where}_{no}", label_visibility="collapsed")
    with keyed(f"face_js_{where}"):
        frame(FACE_PAGE.replace("__NEW__", "true" if new else "false").replace("__FORCE__", "true" if force else "false")
              .replace("__DROP__", "true" if st.session_state.get("stay_bad") else "false").replace("__CH__", challenge).replace("__WH__", where)
              .replace("__IDS__", json.dumps([x["id"] for x in face_list()])), 1)
    if not raw:
        if st.session_state.get(f"face_err_{where}"):
            st.warning(st.session_state.pop(f"face_err_{where}"))
        return None
    st.session_state[f"face_no_{where}"] = no + 1
    st.session_state.pop(f"face_ch_{where}", None)
    try:
        got = json.loads(raw)
        if got.get("err"):
            raise KeyError(got["err"])
        return got, challenge
    except Exception as e:
        name = str(e).strip("'")
        st.session_state[f"face_err_{where}"] = FACE_SAY.get(name, "얼굴인식을 하지 못했어요. 다시 눌러 주세요.")
        st.rerun(scope="fragment" if where == "pick" else "app")

def face_login(where):
    """등록한 기기가 있으면 얼굴인식 단추를 보임. 30일 자동 로그인을 고른 기기는 저절로 열림"""
    try:
        if not GIST_TOKEN or not (face_list() or face_box()["stay"]):
            return ""
    except StoreError:
        return ""
    got = face_button(where, "🙂 얼굴인식으로 열기" if face_list() else "", False, True)
    if got:
        if got[0].get("stay"):
            mark = stay_ok(got[0]["stay"])
            if mark:
                st.session_state["stay_h"] = mark
                return "stay"
            st.session_state["stay_bad"] = True  # 끝난 열쇠는 이 기기에서 지움
            st.session_state[f"face_err_{where}"] = "자동 로그인 기간이 끝났어요. 다시 들어온 뒤 새로 골라 주세요."
            st.rerun()
        try:
            good = face_ok(*got)
        except Exception:
            good = False
        if good:
            return "face"
        st.session_state[f"face_err_{where}"] = "등록된 얼굴인식과 맞지 않아요. 비밀번호로 열어 주세요."
        st.rerun()
    return ""

def chosen_way(said, **device):
    """고른 방법을 이 기기에 적고 창을 닫음"""
    st.session_state.update(device=device, face_said=said, by="", stay_bad=False)
    st.rerun()

@st.dialog("이 폰에서 여는 방법")
def way_dialog():
    by = st.session_state.get("by")
    now = {"face": "얼굴인식으로", "stay": "자동 로그인으로", "pw": "비밀번호로"}.get(by)
    if now:
        st.caption(f"지금은 {now} 들어오셨어요. 기기마다 따로 고를 수 있어요.")
    try:
        face_list()
        # 전에 쓰던 자동 로그인 열쇠는 새로 고르면 못 쓰게 함
        rest = [x for x in face_box()["stay"] if x["h"] != st.session_state.get("stay_h")]
        got = face_button("pick", "🙂 얼굴인식", True, True, force=by == "pw")
        st.caption("열 때마다 얼굴을 확인해요. 가장 안전하고, '패스키 사용'을 한 번 눌러야 해요.")
        if got:
            items = face_list()
            if not got[0].get("have"):
                new = face_new(*got)
                if not new:
                    raise ValueError
                items = (items + [new])[-10:]
            face_save(items, rest)
            chosen_way("얼굴인식으로 바꿨어요. 다음부터 앱을 열면 저절로 얼굴을 확인해요.", face="1", stay=None)
        if st.button(f"📱 {STAY_DAYS}일 자동 로그인", key="way_stay", use_container_width=True):
            token = base64.urlsafe_b64encode(os.urandom(32)).decode().rstrip("=")
            until = time.time() + STAY_DAYS * 86400
            mark = hashlib.sha256(token.encode()).hexdigest()
            face_save(None, rest + [{"h": mark, "until": until, "day": f"{dt.now(KST):%Y.%m.%d}"}])
            st.session_state["stay_h"] = mark
            chosen_way(f"{dt.fromtimestamp(until, KST):%m월 %d일}까지 이 폰에서는 묻지 않고 바로 열려요.", stay=token)
        st.caption("묻지 않고 바로 열려요. 가장 편하지만, 잠금이 풀린 폰을 다른 사람이 쓰면 주식 내역이 보여요.")
        if st.button("🔑 비밀번호로만", key="way_pw", use_container_width=True):
            face_save(None, rest)
            chosen_way("다음부터 이 폰에서는 비밀번호로 열어요.", face="0", stay=None)
        st.caption("열 때마다 비밀번호를 적어요.")
        items, stay = face_list(), face_box()["stay"]
        if items or stay:
            with st.expander(f"모든 기기에서 지우기 (얼굴인식 {len(items)}개, 자동 로그인 {len(stay)}개)"):
                st.caption("폰을 잃어버렸을 때 쓰세요. 비밀번호를 바꿔도 모두 지워져요.")
                if st.button("모두 지우기", key="way_clear", use_container_width=True):
                    face_save([], [])
                    chosen_way("모든 기기의 얼굴인식과 자동 로그인을 지웠어요. 이제 비밀번호로 열어요.", face="0", stay=None)
    except StoreError as e:
        st.error(str(e))
    except (ValueError, KeyError, TypeError):
        st.error("얼굴인식을 등록하지 못했어요. 다시 눌러 주세요.")

@st.fragment
def way_button(top):
    """여는 방법 고르기. 아직 고른 적이 없거나 비밀번호로 들어왔으면 위쪽에도 보임"""
    if not GIST_TOKEN:
        return
    if top:
        device_write()
        said = st.session_state.pop("face_said", None)
        if said:
            st.success(said)
        try:
            face_list()
        except StoreError:
            return
        if said or face_box()["picked"] and st.session_state.get("by") != "pw":
            return
    if st.button("🔐 다음부터 어떻게 열지 고르기" if top else "🔐 이 폰에서 여는 방법 바꾸기", key=f"way_open_{'top' if top else 'low'}", use_container_width=True):
        way_dialog()

def login(where):
    """비밀번호를 맞게 적었으면 True. 한 화면에서 들어가면 다른 화면도 열림"""
    if st.session_state.get("my_ok") == login_box()["round"]:
        return True
    how = face_login(where)
    if how:
        st.session_state.update(my_ok=login_box()["round"], by=how)
        st.rerun()
    with st.form(f"{where}_login"):
        pw = st.text_input("비밀번호", type="password", autocomplete="current-password")
        go = st.form_submit_button("열기")
    if go and check_password(pw):
        st.session_state.update(my_ok=login_box()["round"], by="pw")
        st.rerun()
    return False

# ═══════════════════════════════════════════════════════════
#   미국주식 모으기
# ═══════════════════════════════════════════════════════════
NEW_YORK = ZoneInfo("America/New_York")
US_FAMOUS = {"엔비디아": "NVDA", "애플": "AAPL", "마이크로소프트": "MSFT", "알파벳 A (구글)": "GOOGL", "알파벳 C (구글)": "GOOG", "아마존": "AMZN", "메타": "META",
             "테슬라": "TSLA", "브로드컴": "AVGO", "TSMC": "TSM", "팔란티어": "PLTR", "AMD": "AMD", "넷플릭스": "NFLX", "마이크론": "MU", "인텔": "INTC",
             "일라이 릴리": "LLY", "버크셔 해서웨이 B": "BRK/B", "코카콜라": "KO", "코스트코": "COST", "월마트": "WMT", "JP모건": "JPM", "비자": "V", "리얼티인컴": "O",
             "S&P500 (VOO)": "VOO", "S&P500 (SPY)": "SPY", "S&P500 (IVV)": "IVV", "S&P500 (SPYM)": "SPYM", "나스닥100 (QQQ)": "QQQ", "나스닥100 (QQQM)": "QQQM",
             "나스닥100 3배 (TQQQ)": "TQQQ", "나스닥100 2배 (QLD)": "QLD", "배당성장 (SCHD)": "SCHD", "커버드콜 (JEPI)": "JEPI", "커버드콜 (JEPQ)": "JEPQ",
             "반도체 (SMH)": "SMH", "반도체 (SOXX)": "SOXX", "반도체 3배 (SOXL)": "SOXL", "미국 전체 (VTI)": "VTI", "전세계 (VT)": "VT", "성장주 (VUG)": "VUG",
             "기술주 (XLK)": "XLK", "기술주 (VGT)": "VGT", "금 (GLD)": "GLD", "금 (IAU)": "IAU", "장기국채 (TLT)": "TLT", "비트코인 (IBIT)": "IBIT",
             "스페이스X": "SPCX", "아이온큐": "IONQ", "엔비디아 2배 (NVDL)": "NVDL"}
US_UNITS = {"원": "krw", "달러": "usd", "주": "share"}

@st.cache_data(ttl=86400, show_spinner="미국 종목 목록을 받는 중...")
def load_us_codes():
    """한국투자증권이 공개하는 미국 종목 파일: {티커: [거래소, 이름]}"""
    out = {}
    for market in ("nas", "nys", "ams"):
        r = requests.get(f"https://new.real.download.dws.co.kr/common/master/{market}mst.cod.zip", timeout=20)
        r.raise_for_status()
        with zipfile.ZipFile(io.BytesIO(r.content)) as z:
            text = z.read(z.namelist()[0]).decode("cp949", errors="ignore")
        for line in text.splitlines():
            x = [c.strip() for c in line.split("\t")]
            if len(x) > 8 and x[4] and x[8] in ("2", "3"):
                out.setdefault(x[4].upper(), [market.upper(), x[6] or x[7]])
    return out

def find_us(text, codes):
    """고르거나 적은 글자로 종목을 찾음: ([티커들], 이름)"""
    text = str(text or "").strip()
    known = {f"{k} · {v}": (k, v) for k, v in US_FAMOUS.items()}
    if text in known:
        name, sym = known[text]
        return ([sym] if sym in codes else []), re.sub(r"\s*\([A-Z]+\)$", "", name)
    sym = text.split("·")[-1].strip().upper().replace(".", "/")
    if sym in codes:
        return [sym], codes[sym][1]
    key = flat(text)
    same = [s for s, v in codes.items() if flat(v[1]) == key] or [s for s, v in codes.items() if len(key) > 1 and key in flat(v[1])]
    return same, codes[same[0]][1] if len(same) == 1 else ""

def load_us():
    load_rows()
    items = store_state().get("usa")
    if items is None:
        raise StoreError("저장된 미국주식을 열지 못했어요. 잠시 뒤 다시 해 주세요.")
    # dfrom: 배당을 세기 시작하는 날, dbase: 그 전에 받은 배당(달러, 세후), divs: {배당락일: [주당 달러, 가진 수량]}
    return [{"dfrom": x["since"], "dbase": 0.0, **x, "divs": dict(x.get("divs") or {})} for x in items]

def save_us(items):
    if not store_state()["id"]:
        save_rows(load_rows()[0])
    state = store_state()
    with state["lock"]:
        text = _box().encrypt(json.dumps(items, ensure_ascii=False).encode()).decode()
        _github("PATCH", f"/gists/{state['id']}", json={"files": {"usa.txt": {"content": text}}})
        state["usa"] = items

def store_us(items, message, both=False):
    try:
        before = load_us()
        save_us(items)
    except StoreError as e:
        st.error(str(e))
        return
    if both:
        st.session_state["said"] = message  # 내 종목 화면에서 등록했을 때도 보이게
    st.session_state.update(us_undo=before, us_said=message, us_no=st.session_state.get("us_no", 0) + 1)
    st.rerun()

def us_day(opened):
    """뉴욕 날짜. opened면 오늘 장이 열렸을 때, 아니면 끝났을 때부터 오늘로 침"""
    now = dt.now(NEW_YORK)
    if now.time() < (datetime.time(9, 30) if opened else datetime.time(16, 15)):
        now -= datetime.timedelta(days=1)
    return now.strftime("%Y%m%d")

@st.cache_data(ttl=3600, show_spinner=False)
def _us_days(code, until):
    client = get_kis_client()
    days = client.get_us_daily(code) if client.authenticate() else []
    if not days:
        raise ValueError("no data")  # 실패는 기억하지 않음
    return days

@st.cache_data(ttl=3600, show_spinner=False)
def _fx_days(until):
    client = get_kis_client()
    days = client.get_fx_daily() if client.authenticate() else {}
    if not days:
        raise ValueError("no data")
    return days

def grow(x, days, fx_days, fx, until):
    """매일 모으기로 산 것을 더함: (수량, 산 돈(달러), 더한 날 수, 마지막 날). 산 가격은 그날 시가와 종가의 가운데"""
    qty, cost, n, last = x["qty"], x["cost"], 0, x["since"]
    if x["on"] and x["amount"]:
        for d in days:
            if not x["since"] < d["date"] <= until:
                continue
            rate = fx
            if x["kind"] == "krw" and fx_days:
                rate = fx_days.get(d["date"]) or fx_days.get(max((k for k in fx_days if k <= d["date"]), default=""), fx)
            if x["kind"] == "krw" and not rate:
                break
            usd = x["amount"] * d["price"] if x["kind"] == "share" else x["amount"] / rate if x["kind"] == "krw" else x["amount"]
            qty, cost, n, last = qty + usd / d["price"], cost + usd, n + 1, d["date"]
    return qty, cost, n, last

DIV_BACK = {"지난 1달": 31, "지난 2달": 61, "지난 3달": 92, "지난 6달": 183, "지난 1년": 365, "지난 2년": 730}
DIV_TAX = 0.15  # 미국에서 먼저 떼는 세금

def yahoo_dividends(sym, start):
    """야후 파이낸스의 배당 {배당락일: 주당 달러}"""
    begin = int(datetime.datetime.strptime(start, "%Y%m%d").timestamp())
    data = requests.get(f"https://query1.finance.yahoo.com/v8/finance/chart/{sym.replace('/', '-')}", timeout=8, headers={"User-Agent": "Mozilla/5.0"},
                        params={"period1": begin, "period2": int(time.time()) + 86400, "interval": "1d", "events": "div"}).json()
    found = ((data["chart"]["result"][0].get("events") or {}).get("dividends") or {}).values()
    return {dt.fromtimestamp(x["date"], NEW_YORK).strftime("%Y%m%d"): float(x["amount"]) for x in found if x.get("amount")}

def day_gap(a, b):
    f = lambda d: datetime.datetime.strptime(d, "%Y%m%d")
    return abs((f(a) - f(b)).days)

@st.cache_resource
def div_box():
    return {"data": {}, "tried": {}, "busy": False, "lock": threading.Lock()}

def us_dividends(wants):
    """{티커: {배당락일: 주당 달러}}. 가지고 있는 것을 바로 돌려주고 새 배당은 뒤에서 받음(6시간마다, 실패하면 10분 뒤 다시)"""
    client, box, now = get_kis_client(), div_box(), time.time()
    need = [(s, d) for s, d in wants.items() if now - box["tried"].get((s, d), 0) > (21600 if (s, d) in box["data"] else 600)]
    with box["lock"]:
        start = bool(need) and not box["busy"]
        if start:
            box["busy"] = True
    if start:
        def work():
            try:
                for sym, day in need:
                    box["tried"][(sym, day)], out, good = time.time(), {}, False
                    try:
                        out, good = yahoo_dividends(sym, day), True
                    except Exception:
                        pass
                    try:  # 야후가 안 되면 한국투자증권에서
                        if not good and client.authenticate():
                            out, good = client.get_us_dividends(sym, day), True
                    except Exception:
                        pass
                    if good:
                        box["data"][(sym, day)] = out
            finally:
                box["busy"] = False
        threading.Thread(target=work, daemon=True).start()
    return {s: box["data"].get((s, d)) for s, d in wants.items()}

def add_dividends(saved, fx):
    """새로 나온 배당을 saved의 divs에 더함. 더한 게 있으면 True. 수량은 배당락 전날까지 모은 것"""
    wants = {}
    for x in saved:
        wants[x["sym"]] = min(wants.get(x["sym"], "99999999"), x["dfrom"])
    events, today, new = us_dividends(wants), dt.now(NEW_YORK).strftime("%Y%m%d"), False
    for x in saved:
        for ex, amount in sorted((events.get(x["sym"]) or {}).items()):
            if not x["dfrom"] < ex <= today or any(day_gap(ex, e) <= 3 for e in x["divs"]):
                continue
            qty = x["qty"]
            if ex > x["since"] and x["on"] and x["amount"]:
                before = (datetime.datetime.strptime(ex, "%Y%m%d") - datetime.timedelta(days=1)).strftime("%Y%m%d")
                try:
                    days = _us_days(us_code(x), us_day(False))
                    fx_days = _fx_days(us_day(False)) if x["kind"] == "krw" else {}
                except Exception:
                    continue  # 수량을 계산할 수 있을 때 다시
                qty = grow(x, days, fx_days, fx, before)[0]
            if qty:
                x["divs"][ex] = [amount, round(qty, 8)]
                new = True
    return new

def us_bank_day(d):
    """미국에서 돈이 오가는 날인지 (주말과 연방 공휴일은 아님)"""
    def fixed(m, n):  # 토요일이면 금요일, 일요일이면 월요일에 쉼. 새해 첫날이 토요일이면 앞당겨 쉬지 않음
        h = datetime.date(d.year, m, n)
        return h + datetime.timedelta(days={5: 0 if m == 1 else -1, 6: 1}.get(h.weekday(), 0))
    nth = (d.day - 1) // 7 + 1
    monday = d.weekday() == 0 and ((d.month, nth) in ((1, 3), (2, 3), (9, 1)) or d.month == 5 and d.day > 24)
    return not (d.weekday() > 4 or d in (fixed(1, 1), fixed(6, 19), fixed(7, 4), fixed(12, 25)) or monday or (d.month, nth, d.weekday()) == (11, 4, 3))

def div_rows(x):
    """배당 목록 [(들어오는 날, 주당 달러, 수량, 세후 달러)]. 붙여넣은 실제 기록(real)이 있는 날까지는 그것만 쓰고 그 뒤는 계산한 것. 매주 주는 종목은 배당락 다음 은행 영업일에 들어옴. 다른 종목은 날을 몰라서 배당락일"""
    if "rows" in x:  # 여러 계좌를 합쳐 볼 때
        return x["rows"]
    real = x.get("real") or {}
    days, out = sorted(x["divs"]), [(d, None, None, v) for d, v in real.items()]
    end = max((min(d[:6] + "31", x.get("asof") or "9") if d.endswith("00") else d for d in real), default="")
    day = lambda d: datetime.datetime.strptime(d, "%Y%m%d").date()
    weekly = any((day(b) - day(a)).days <= 10 for a, b in zip(days, days[1:]))
    for ex in days:
        pay = day(ex)
        if weekly:
            pay += datetime.timedelta(days=1)
            while not us_bank_day(pay):
                pay += datetime.timedelta(days=1)
        pay, (a, q) = pay.strftime("%Y%m%d"), x["divs"][ex]
        if pay > end:
            out.append((pay, a, q, a * q * (1 - DIV_TAX)))
    return sorted(out, key=lambda p: p[0])

def paste_records(items, text):
    """붙여넣은 증권사 기록을 items에 넣음: (넣은 종목 수, 배당 건수, 배당 달러 합계, 못 넣은 종목들). 첫 줄은 증권사, 그 뒤는
    '기준일 2026-12-30', '보유 SCHD 8.31주 42341원', '2026-12-28 CONY 0.30', 날을 모르면 '2026-12 JEPI 1.52'. 끝에 '세전'이 있으면 세금 15%를 뺌"""
    broker, asof, hold, got, lost = "", "", {}, {}, set()
    for l in (l.strip() for l in text.splitlines()):
        have = re.fullmatch(r"보유\s+([A-Z./]+)\s+([\d.]+)주\s+([\d.,]+)(원|달러)", l)
        paid = re.fullmatch(r"(\d{4})-(0[1-9]|1[0-2])(?:-(\d\d))?\s+([A-Z./]+)\s+\$?(\d+(?:\.\d+)?)(\s+세전)?", l)
        base = re.fullmatch(r"기준일\s+(\d{4})-(\d\d)-(\d\d)", l)
        if have:
            hold[have[1]] = (float(have[2]), float(have[3].replace(",", "")), have[4])
        elif paid:
            datetime.date(int(paid[1]), int(paid[2]), int(paid[3] or 1))
            got.setdefault(paid[4], {})[paid[1] + paid[2] + (paid[3] or "00")] = float(paid[5]) * (1 - DIV_TAX if paid[6] else 1)
        elif base:
            asof = datetime.date(int(base[1]), int(base[2]), int(base[3])).strftime("%Y%m%d")
        elif l and not broker and not hold and not got and not re.search(r"\d", l):
            broker = split_acc(l)[0]
        elif l:
            raise ValueError(f"이 줄을 읽지 못했어요: {l}")
    mine = lambda sym: next((x for x in items if x["sym"] == sym and (not broker or split_acc(x["acc"])[0] == broker)), None)
    if hold:
        if not broker or not asof:
            raise ValueError("증권사 이름과 기준일이 있어야 해요.")
        try:
            codes = load_us_codes()
        except Exception:
            raise ValueError("미국 종목 목록을 받지 못했어요. 잠시 뒤 다시 해 주세요.")
        lost = {s for s in hold if s not in codes}
        fx, client = 1.0, get_kis_client()
        if any(v[2] == "원" for s, v in hold.items() if s not in lost):
            ready = client.authenticate()
            fx = next((p["fx"] for p in (client.get_price(f"US:{codes[s][0]}:{s}") for s in hold if s not in lost and ready) if p and p.get("fx")), 0)
            if not fx:
                raise ValueError("환율을 받지 못했어요. 잠시 뒤 다시 해 주세요.")
        nice = {v: re.sub(r"\s*\([A-Z]+\)$", "", k) for k, v in US_FAMOUS.items()}
        early = (datetime.datetime.strptime(asof, "%Y%m%d") - datetime.timedelta(days=30)).strftime("%Y%m%d")
        for sym, (qty, avg, unit) in hold.items():
            if sym in lost:
                continue
            x = mine(sym)
            if not x:
                x = {"sym": sym, "exch": codes[sym][0], "name": nice.get(sym) or codes[sym][1], "acc": own_acc(items, broker), "amount": 0.0, "kind": "krw", "on": False,
                     "dfrom": early, "dbase": 0.0, "divs": {}}
                items.append(x)
            # back: 배당 시작일을 이미 정함, fresh: 모으기를 켤 때 기준일 다음 날부터 더함
            x.update(qty=qty, cost=qty * (avg / fx if unit == "원" else avg), since=asof, asof=asof, back=1, fresh=1)
    count, total = 0, 0.0
    for sym, days in got.items():
        x = mine(sym)
        if not x:
            lost.add(sym)
            continue
        x["real"] = {**(x.get("real") or {}), **days}
        if asof:
            x["asof"] = asof
        count, total = count + len(days), total + sum(days.values())
    return len([s for s in hold if s not in lost]), count, total, sorted(lost)

def plan_form(items, mine, acc, no):
    """종목마다 매일 모으는 금액을 한 화면에서 고름"""
    every = st.pills("모든 종목을 한 번에", ["1,000원", "2,000원", "3,000원"], key=f"pf_all_{no}_{acc}")
    now = grown_us(items)[0]
    with st.form(f"pf_{no}_{acc}_{every}", border=False):
        chosen = {}
        for i in mine:
            x = items[i]
            live, options = x["on"] and x["amount"], ["안 함", "1,000원", "2,000원", "3,000원"]
            old = "안 함" if not live else f"{x['amount']:,.0f}원" if x["kind"] == "krw" else plan_text(x)
            if old not in options:
                options.append(old)
            got = st.pills(f"{us_title(x)[0]} ({qty_text(round(now[i]['qty'], 4))}주)", options, default=every or old, key=f"pf_{no}_{acc}_{every}_{i}")
            if got and got != old:
                chosen[i] = 0 if got == "안 함" else float(got.replace(",", "").rstrip("원"))
        go = st.form_submit_button("모으는 금액 저장", type="primary", use_container_width=True)
    st.caption("고른 금액만큼 미국 장이 열린 날마다 그날 가격으로 샀다고 보고 수량을 저절로 더해요. 다른 금액은 '고치기'에서 적을 수 있어요.")
    if go and not chosen:
        st.info("바뀐 금액이 없어요.")
    elif go:
        for i, amount in chosen.items():
            x, g = items[i], now[i]
            live = x["on"] and x["amount"]
            x = {**x, "qty": g["qty"], "cost": g["cost"], "since": g["last"] if live or x.get("fresh") else us_day(True), "on": amount > 0}
            if amount:
                x.update(amount=amount, kind="krw")
                x.pop("fresh", None)
            items[i] = x
        day = sum(items[i]["amount"] for i in mine if items[i]["on"] and items[i]["kind"] == "krw")
        store_us(items, f"{acc}에서 매일 {day:,.0f}원씩 모으는 것으로 저장했어요.")

def div_net(x, month=None):
    """받은 배당(달러, 세금 뺀 것). month가 있으면 그 달만. 아직 안 들어온 것은 빼고 셈"""
    today = dt.now(KST).strftime("%Y%m%d")
    got = sum(net for pay, _, _, net in div_rows(x) if pay <= today and (not month or pay.startswith(month)))
    return got + (0 if month else x["dbase"])

def div_start(saved):
    """배당 기록은 2026년 12월 말에 생겨서, 그달에 등록한 종목은 12월 초 배당부터 세게 한 번만 고침. 고친 게 있으면 True"""
    todo = [x for x in saved if not x.get("back")]
    for x in todo:
        x["back"] = 1
        if "20261201" <= x["dfrom"] <= "20261231" and not x["dbase"]:
            x["dfrom"] = "20261130"
    return bool(todo)

def us_title(x):
    """영어로 긴 이름과 '커버드콜'처럼 여럿이 같이 쓰는 이름은 티커를 앞에"""
    if f"{x['name']} ({x['sym']})" in US_FAMOUS:
        return x["sym"], x["name"]
    if len(x["name"]) > 16 and x["name"].isascii():
        return x["sym"], x["name"].title()[:26] + ("…" if len(x["name"]) > 26 else "")
    return x["name"], x["sym"]

def us_code(x):
    return f"US:{x['exch']}:{x['sym']}"

def grown_us(items):
    """(오늘까지 모은 것을 더한 목록, 시세, 환율, 계산 못 한 종목들). 시세를 못 받으면 시세는 None"""
    prices = live_prices(tuple(sorted({us_code(x) for x in items})), "us") if items else {}
    fx = next((p["fx"] for p, _ in sorted((prices or {}).values(), key=lambda v: -v[1]) if p.get("fx")), 0)
    until, fx_days = us_day(False), {}
    if not fx or any(x["on"] and x["kind"] == "krw" for x in items):
        try:
            fx_days = _fx_days(until)
        except Exception:
            pass
    fx = fx or (fx_days[max(fx_days)] if fx_days else 0)
    need = sorted({us_code(x) for x in items if x["on"] and x["amount"] and x["since"] < until})
    def get(code):
        try:
            return _us_days(code, until)
        except Exception:
            return None
    history = {c: get(c) for c in need}
    out, lost = [], []
    for x in items:
        code = us_code(x)
        if code in need and history[code] is None:
            lost.append(x["name"])
        qty, cost, n, last = grow(x, history.get(code) or [], fx_days, fx, until)
        out.append({**x, "qty": qty, "cost": cost, "days": n, "last": last})
    return out, prices, fx, lost

def qty_text(q):
    return f"{q:,.6f}".rstrip("0").rstrip(".") or "0"

def plan_text(x):
    if not x["amount"]:
        return ""
    amount = f"{x['amount']:,.0f}원" if x["kind"] == "krw" else f"${x['amount']:,.2f}" if x["kind"] == "usd" else f"{qty_text(x['amount'])}주"
    return f"매일 {amount}씩" + ("" if x["on"] else " (쉬는 중)")

def us_avg(avg, code):
    """평균가를 원화로 적었으면 달러로 바꿈 (지금 가격의 100배가 넘으면 원화로 봄)"""
    client = get_kis_client()
    p = client.get_price(code) if client.authenticate() else None
    return avg / p["fx"] if p and p.get("fx") and avg > p["price"] * 100 else avg

def us_add(items, mine, acc, no):
    used = [f"{x['name']} · {x['sym']}" for x in items]
    options = list(dict.fromkeys(used + [f"{k} · {v}" for k, v in US_FAMOUS.items()]))
    with st.form(f"us_add_{no}", border=False):
        try:
            text = st.selectbox("종목", options, index=None, placeholder="고르거나 티커를 적어요 (예: NVDA)", accept_new_options=True)
        except TypeError:  # 옛날 Streamlit
            text = st.text_input("종목 (티커)", placeholder="예: NVDA")
        c1, c2 = st.columns([2, 1])
        amount = c1.number_input("매일 모으는 금액", min_value=0.0, value=None, step=1.0, format="%g", placeholder="예: 10000")
        unit = c2.selectbox("단위", list(US_UNITS))
        c3, c4 = st.columns(2)
        qty = c3.number_input("지금 가진 수량 (주)", min_value=0.0, value=None, step=0.000001, format="%.6f", placeholder="예: 1.234567")
        avg = c4.number_input("평균 매수가", min_value=0.0, value=None, step=0.01, format="%.4f", placeholder="달러나 원")
        go = st.form_submit_button("추가하기", type="primary", use_container_width=True)
    st.caption("수량은 소수점까지 그대로 적어요. 오늘 처음 모으기 시작했으면 비워 두세요. 평균 매수가는 달러로 적고, 앱에 원화로만 나오면 원화로 적어도 돼요.")
    if go:
        try:
            codes = load_us_codes()
        except Exception:
            st.error("미국 종목 목록을 받지 못했어요. 잠시 뒤 다시 해 주세요.")
            return
        found, name = find_us(text, codes)
        if not text:
            st.error("종목을 골라 주세요.")
        elif not found:
            st.error("그 종목을 찾지 못했어요. 티커로 적어 주세요. 예: 엔비디아는 NVDA")
        elif len(found) > 1:
            st.warning("여러 종목이 있어요. 이 가운데 티커를 적어 주세요: " + ", ".join(f"{codes[s][1]} {s}" for s in found[:8]))
        elif bool(qty) != bool(avg):
            st.error("수량과 평균 매수가는 둘 다 적거나 둘 다 비워 주세요.")
        elif not amount and not qty:
            st.error("매일 모으는 금액이나 지금 가진 수량을 적어 주세요.")
        elif any(x["sym"] == found[0] and flat(x["acc"]) == flat(acc) for x in items):
            st.error("이 계좌에 이미 있는 종목이에요. '고치기'에서 바꿔 주세요.")
        else:
            x = {"sym": found[0], "exch": codes[found[0]][0], "name": name, "acc": acc, "qty": float(qty or 0), "cost": 0.0,
                 "since": us_day(True), "amount": float(amount or 0), "kind": US_UNITS[unit], "on": bool(amount)}
            x["cost"] = x["qty"] * us_avg(avg, us_code(x)) if qty else 0.0
            st.session_state["us_acc"] = acc  # 다음 추가 때 같은 계좌가 골라져 있게
            store_us(items + [x], f"{acc}에 {name}을(를) 추가했어요. {plan_text(x)}")

def us_edit(items, mine, acc, no):
    now = grown_us(items)[0]
    i = st.selectbox("고칠 종목", mine, key=f"us_which_{no}_{acc}", format_func=lambda i: " ".join(us_title(items[i])))
    old, x = items[i], now[i]
    avg0 = round(x["cost"] / x["qty"], 4) if x["qty"] else 0.0
    with st.form(f"us_edit_{no}_{i}", border=False):
        c1, c2 = st.columns([2, 1])
        amount = c1.number_input("매일 모으는 금액", min_value=0.0, value=float(x["amount"]), step=1.0, format="%g")
        unit = c2.selectbox("단위", list(US_UNITS), index=list(US_UNITS.values()).index(x["kind"]))
        on = st.toggle("모으는 중 (끄면 잠시 쉬기)", value=x["on"])
        c3, c4 = st.columns(2)
        qty = c3.number_input("수량 (주)", min_value=0.0, value=round(float(x["qty"]), 6), step=0.000001, format="%.6f")
        avg = c4.number_input("평균 매수가", min_value=0.0, value=avg0, step=0.01, format="%.4f")
        to = move_acc(items, True, x["acc"], f"us_move_{no}_{i}")
        c5, c6 = st.columns(2)
        keep = c5.form_submit_button("고친 내용 저장", type="primary", use_container_width=True)
        drop = c6.form_submit_button("이 종목 지우기", use_container_width=True)
    st.caption("수량과 평균 매수가는 저절로 계산한 값이에요. 가끔 증권사 앱의 숫자로 고쳐 주시면 정확해져요.")
    if drop:
        store_us(items[:i] + items[i + 1:], f"{x['name']}을(를) 지웠어요.")
    elif keep:
        changed = abs(qty - round(x["qty"], 6)) > 1e-9 or abs(avg - avg0) > 1e-9
        if qty and not avg:
            st.error("평균 매수가를 적어 주세요.")
        else:
            new = {**old, "amount": float(amount), "kind": US_UNITS[unit], "on": bool(on and amount), "acc": to,
                   "qty": x["qty"], "cost": x["cost"], "since": x["last"]}
            new.pop("fresh", None)
            if changed:
                new.update(qty=float(qty), cost=qty * us_avg(avg, us_code(x)) if avg != avg0 else qty * avg0, since=us_day(True))
            elif not (old["on"] and old["amount"]) and not old.get("fresh"):
                new["since"] = us_day(True)  # 쉬던 날은 모으지 않은 것으로
            store_us(items[:i] + [new] + items[i + 1:], f"{x['name']}을(를) 고쳤어요.")

def us_div(items, mine, acc, no):
    st.caption("배당금은 저절로 찾아서 더해요. 지난 배당도 넣으려면 가지고 있던 기간을 고르세요. 지금 수량으로 어림해 더해요. "
               "증권사 앱에 받은 배당금 합계가 나오면 기간은 그대로 두고 아래 칸에 달러로 적는 게 더 정확해요.")
    with st.form(f"us_div_{no}_{acc}", border=False):
        typed = []
        for i in mine:
            x = items[i]
            st.markdown(f"**{html.escape(us_title(x)[0])}**")
            c1, c2 = st.columns(2)
            typed.append((c1.selectbox("지난 배당 더하기", [f"{x['dfrom'][:4]}.{x['dfrom'][4:6]}.{x['dfrom'][6:]}부터 (지금)", *DIV_BACK], key=f"ud_{no}_{i}"),
                          c2.number_input("전에 받은 배당금 ($, 세후)", min_value=0.0, value=float(x["dbase"]) or None, step=0.01, format="%.2f", key=f"ub_{no}_{i}")))
        go = st.form_submit_button("배당 설정 저장", type="primary", use_container_width=True)
    if go:
        for x, (day, base) in zip([items[i] for i in mine], typed):
            if day in DIV_BACK:
                x["dfrom"] = (dt.now(NEW_YORK) - datetime.timedelta(days=DIV_BACK[day])).strftime("%Y%m%d")
            x["dbase"] = float(base or 0)
            x["divs"] = {d: v for d, v in x["divs"].items() if d > x["dfrom"]}
        store_us(items, "배당 설정을 저장했어요. 지난 배당은 1분 안에 저절로 더해져요.")

@st.fragment
def edit_us():
    said = st.session_state.pop("us_said", None)
    slot = st.container()  # 알림이 생겨도 펼친 칸이 닫히지 않게
    if said:
        slot.success(said)
    with st.expander("증권사 추가"):
        try:
            broker_form(True, load_us())
        except StoreError as e:
            st.error(str(e))
        if st.session_state.get("us_undo") is not None and st.button("방금 바꾼 것 되돌리기", key="us_undo_go"):
            store_us(st.session_state["us_undo"], "되돌렸어요.")

@st.fragment
def paste_box():
    """받은 글을 그대로 붙여넣는 칸"""
    with st.expander("기록 붙여넣기"):
        try:
            items, no = load_us(), st.session_state.get("us_no", 0)
        except StoreError as e:
            st.error(str(e))
            return
        with st.form(f"us_real_{no}", border=False):
            text = st.text_area("증권사 기록 붙여넣기 (종목, 배당)", placeholder="토스증권\n2026-12-28 CONY 0.30", height=120, key=f"us_paste_{no}")
            if st.form_submit_button("붙여넣은 기록 저장", type="primary", use_container_width=True):
                try:
                    kinds, count, total, lost = paste_records(items, text)
                except ValueError as e:
                    st.error(str(e))
                else:
                    gone = f" 못 넣은 종목: {', '.join(lost)}." if lost else ""
                    if kinds:
                        st.session_state.update(desk={"us": True, "acc": own_acc(items, split_acc(text.strip().splitlines()[0])[0]), "tab": "모으기"}, desk_no=st.session_state.get("desk_no", 0) + 1)
                    if kinds or count:
                        store_us(items, (f"{kinds}종목을 등록했어요. " if kinds else "") + (f"실제 배당 {count}건, 세후 ${total:,.2f}를 넣었어요." if count else "")
                                 + gone + (" 열린 창에서 모으는 금액을 골라 주세요." if kinds else ""))
                    else:
                        st.error("넣을 내용을 찾지 못했어요." + gone)
        st.caption("붙여넣은 배당은 그 금액을 쓰고, 그 뒤 배당은 저절로 더해요. 같은 것을 두 번 넣어도 겹치지 않아요.")

def us_open():
    now = dt.now(NEW_YORK)
    return now.weekday() < 5 and datetime.time(4, 0) <= now.time() <= datetime.time(20, 0)

@st.fragment(run_every=10 if us_open() else 60)
def show_us():
    try:
        saved = load_us()
    except StoreError as e:
        st.error(str(e))
        return
    if not saved:
        st.info("아직 종목이 없어요. 위의 '증권사 추가'에서 증권사를 고르고, 생긴 이름을 눌러 종목을 넣어 주세요.")
        empty_heads(True, [])
        return
    items, prices, fx, lost = grown_us(saved)
    if prices is None:
        st.error("한국투자증권 인증에 실패했어요. 1분 뒤 저절로 다시 시도해요.")
        return
    if not fx:
        st.error("환율을 받지 못했어요. 잠시 뒤 저절로 다시 시도해요.")
        return
    moved = div_start(saved)
    fold, paid = any(x["days"] >= 30 for x in items) and not lost, add_dividends(saved, fx) or moved
    for old, x in zip(saved, items):
        x["divs"] = old["divs"]
        if fold:  # 가끔 저장해 두어 오래된 날도 빠지지 않게
            old.update(qty=x["qty"], cost=x["cost"], since=x["last"])
    if fold or paid:
        try:
            save_us(saved)
        except StoreError:
            pass
    got = max((t for _, t in prices.values()), default=time.time())
    for x in items:
        x["p"] = prices.get(us_code(x), (None, 0))[0]
        x["broker"], x["account"] = split_acc(x["acc"])
    brokers = sorted({x["broker"] or "증권사 미기재" for x in items})  # 한국 화면과 같게 증권사, 계좌 순서로 고름
    pick = st.pills("증권사", ["종합", "전체"] + brokers, default="전체", key="us_broker", label_visibility="collapsed")
    merge = pick == "종합"
    if pick in brokers:
        items = [x for x in items if (x["broker"] or "증권사 미기재") == pick]
    names = sorted({x["account"] for x in items})
    if not merge and len({x["broker"] for x in items}) == 1 and len(names) > 1:
        pick = st.pills("계좌", [""] + names, default="", key="us_account", label_visibility="collapsed", format_func=lambda n: acc_label(n) if n else "모든 계좌")
        if pick:
            items = [x for x in items if x["account"] == pick]
    ok = [x for x in items if x["p"]]
    value, cost = sum(x["qty"] * x["p"]["price"] for x in ok) * fx, sum(x["cost"] for x in ok) * fx
    today, gain = sum(x["qty"] * x["p"]["diff"] for x in ok) * fx, value - cost
    this = dt.now(KST).strftime("%Y%m")
    div, div_month = sum(div_net(x) for x in items) * fx, sum(div_net(x, this) for x in items) * fx
    daily = sum(x["amount"] * (1 if x["kind"] == "krw" else fx if x["kind"] == "usd" else fx * x["p"]["price"] if x["p"] else 0) for x in items if x["on"])
    def cell(label, text, sub="", v=0):
        return (f"<div style='flex:1 1 0;min-width:0;padding:9px 12px'><div style='display:flex;flex-wrap:wrap;justify-content:space-between;align-items:baseline;gap:0 8px'>"
                f"<span style='font-size:15px;opacity:.75;white-space:nowrap'>{label}</span>"
                f"<b style='font-size:clamp(16px,4.4vw,21px);margin-left:auto;white-space:nowrap;color:{color(v) if v else 'inherit'}'>{text}</b></div>"
                f"<div style='font-size:12px;text-align:right;min-height:18px;color:{color(v)}'>{sub}</div></div>")
    def pair(a, b):
        return f"<div style='display:flex;border-top:1px solid #94a3b833'>{a}<div style='width:1px;background:#94a3b833'></div>{b}</div>"
    st.markdown("<div style='border:1px solid #94a3b855;border-radius:12px;overflow:hidden'>"
                "<div style='display:grid;grid-template-columns:1fr auto 1fr;align-items:baseline;gap:8px;padding:12px'><b style='font-size:17px;white-space:nowrap'>총 손익</b>"
                f"<div style='display:flex;flex-wrap:wrap;justify-content:center;align-items:baseline;gap:0 10px'><b style='font-size:clamp(20px,6vw,28px);white-space:nowrap;color:{color(gain)}'>{gain:+,.0f}원</b>"
                f"<span style='font-size:clamp(14px,4vw,18px);white-space:nowrap;color:{color(gain)}'>{gain / cost * 100 if cost else 0:+.2f}%</span></div><span></span></div>"
                + pair(cell("총 매입", f"{cost:,.0f}", f"${cost / fx:,.2f}"), cell("총 평가", f"{value:,.0f}", f"${value / fx:,.2f}"))
                + pair(cell("하루 모으기", f"{daily:,.0f}", f"{sum(x['on'] for x in items)}개 모으는 중"),
                       cell("오늘의 변동", f"{today:+,.0f}", f"{today / (value - today) * 100:+.2f}%" if value - today > 0 else "", today))
                + pair(cell("누적 배당금", f"{div:,.0f}", f"이번 달 {div_month:,.0f}원, 세후"),
                       cell("배당 포함", f"{gain + div:+,.0f}", f"{(gain + div) / cost * 100:+.2f}%" if cost else "", gain + div))
                + "</div>", unsafe_allow_html=True)
    groups = {}
    for x in items:
        groups.setdefault("" if merge else f"{x['broker']} {acc_label(x['account'])}", []).append(x)
    worth = lambda rows: sum(x["qty"] * x["p"]["price"] for x in rows if x["p"])
    for title, rows in sorted(groups.items(), key=lambda g: -worth(g[1])):
        if title:
            v, c = worth(rows) * fx, sum(x["cost"] for x in rows if x["p"]) * fx
            acc_head(True, rows[0]["acc"], title, f"<span style='font-size:15px;margin-left:auto'>{v:,.0f}원 <b style='color:{color(v - c)}'>{v - c:+,.0f}원"
                     + (f" ({(v / c - 1) * 100:+.1f}%)" if c else "") + "</b></span>" if len(groups) > 1 else "")
        else:
            both = {}
            for x in rows:
                y = both.setdefault(x["sym"], {**x, "qty": 0, "cost": 0, "days": 0, "all": True, "rows": [], "dbase": 0.0})
                y["dbase"] += x["dbase"]
                y["rows"] = sorted(y["rows"] + div_rows(x), key=lambda p: p[0])
                y["qty"], y["cost"] = y["qty"] + x["qty"], y["cost"] + x["cost"]
            rows = list(both.values())
        listed = sorted(rows, key=lambda x: -x["cost"] if merge else -worth([x]))
        spent = sum(x["cost"] for x in listed)
        if merge:
            st.markdown(f"**{len(listed)}종목** · 산 금액이 큰 순서예요.")
        for x in listed:
            avg = x["cost"] / x["qty"] if x["qty"] else 0
            info = f"{qty_text(x['qty'])}주" + (f", 평균 ${avg:,.2f}" if avg else "")
            note = (f"비중 {x['cost'] / spent * 100:.1f}%" if spent else "") if merge else plan_text(x) + (f", {x['days']}일치 더함" if x["days"] else "")
            paid_line = ""
            if div_rows(x) or x["dbase"]:
                now = dt.now(KST).strftime("%Y%m%d")
                came = [p for p in div_rows(x) if p[0] <= now]
                last = came[-1] if came else None
                paid_line = (f"<div style='flex-basis:100%;display:flex;flex-wrap:wrap;justify-content:space-between;gap:0 10px;font-size:14px'><span><span style='opacity:.65'>누적 배당</span> <b style='color:#b98a2f'>{div_net(x) * fx:,.0f}원</b>"
                             + (f" <span style='opacity:.65'>{len({p[0] for p in came})}번</span>" if came else "") + "</span>"
                             + (f"<span style='opacity:.65'>{int(last[0][4:6])}{'월' if last[0].endswith('00') else f'/{int(last[0][6:])}'} {f'주당 ${last[1]:.3f}' if last[1] else f'${last[3]:.2f}'}</span>" if last else "") + "</div>")
            if x["p"]:
                p, v = x["p"], x["qty"] * x["p"]["price"] * fx
                g = v - x["cost"] * fx
                right = (f"<div style='font-size:20px;font-weight:700'>${p['price']:,.2f} <span style='font-size:14px;color:{color(p['pct'])}'>{p['pct']:+.2f}%</span></div>"
                         + (f"<div style='font-size:15px;font-weight:600;color:{color(g)}'>{g:+,.0f}원 ({(p['price'] / avg - 1) * 100:+.1f}%)</div>" if avg else ""))
                sums = (f"<div style='flex-basis:100%;display:flex;flex-wrap:wrap;justify-content:space-between;gap:0 10px;font-size:14px'><span><span style='opacity:.65'>총 매입</span> <b>{x['cost'] * fx:,.0f}원</b></span>"
                        f"<span><span style='opacity:.65'>총 평가</span> <b>{v:,.0f}원</b></span></div>")
            else:
                right, sums = "<div style='color:#94a3b8'>시세를 못 받았어요</div>", ""
            main, small = us_title(x)
            mine = x["sym"] + "_" + ("all" if merge else x["acc"])  # 같은 종목이 여러 계좌에 있어도 누른 것만 펼침
            with keyed(f"card_us_{mine}"):
                st.markdown(f"<div style='display:flex;flex-wrap:wrap;justify-content:space-between;gap:4px 8px;padding:10px 2px'>"
                            f"<div><div style='font-size:17px;font-weight:700'>{html.escape(main)} <span style='font-size:13px;opacity:.6;white-space:nowrap'>차트 ›</span></div>"
                            f"<div style='font-size:13px;opacity:.6'>{html.escape(small)}</div>"
                            f"<div style='font-size:13px;opacity:.7'>{info}</div><div style='font-size:13px;color:#b98a2f'>{html.escape(note)}</div></div>"
                            f"<div style='text-align:right;margin-left:auto'>{right}</div>{sums}{paid_line}</div>", unsafe_allow_html=True)
                if st.button(f"{main} 차트", key=f"pick_us_{mine}"):
                    every = [{"name": us_title(y)[0], "code": us_code(y), "avg": y["cost"] / y["qty"] if y["qty"] else 0, "qty": y["qty"],
                              "price": y["p"] and y["p"]["price"], "pct": y["p"] and y["p"]["pct"]} for y in listed]
                    solo_open(every[listed.index(x)], "us", every)
    if not merge:
        empty_heads(True, saved)
    log, now = sorted(((d, us_title(x)[0], x["broker"], f"{qty_text(q)}주 x ${a:.3f}" if a else "실제 입금액", net) for x in items for d, a, q, net in div_rows(x)), key=lambda p: p[0], reverse=True), dt.now(KST).strftime("%Y%m%d")
    late = sorted({x["name"] for x in items if us_dividends({x["sym"]: min(y["dfrom"] for y in saved if y["sym"] == x["sym"])})[x["sym"]] is None})
    with st.expander("배당금 내역"):
        if not log:
            st.caption("아직 더해진 배당이 없어요. 배당락일이 지나면 저절로 나와요. 지난 배당은 증권사 이름을 누르고 '배당'에서 기간을 고르면 더해져요.")
        months = {}
        if late:
            st.caption(f"⏳ 배당 자료를 받는 중이에요: {', '.join(late)}. 10분이 지나도 그대로면 알려 주세요.")
        for d, _, _, _, net in log:
            if d > now:
                continue
            months[d[:6]] = months.get(d[:6], 0) + net
        line = "<div style='display:flex;justify-content:space-between;gap:8px;padding:5px 2px;border-bottom:1px solid #94a3b833;font-size:14px'><span>{}</span><b>{}</b></div>"
        st.markdown("".join(line.format(f"{m[:4]}년 {int(m[4:])}월", f"{v * fx:,.0f}원 <span style='opacity:.6;font-weight:400'>${v:,.2f}</span>") for m, v in months.items()), unsafe_allow_html=True)
        if log:
            st.caption("날짜별 배당 (세후). 매주 주는 종목은 들어오는 날, 다른 종목은 배당락일이에요")
            st.markdown("".join(line.format(f"{int(d[4:6])}{'월' if d.endswith('00') else f'/{int(d[6:])}'}{' <i>예정</i>' if d > now else ''} <b>{html.escape(n)}</b> <span style='opacity:.6'>{html.escape(b)}, {how}</span>", f"${net:,.2f}")
                                for d, n, b, how, net in log[:40]), unsafe_allow_html=True)
    miss = [x["name"] for x in items if not x["p"]]
    st.caption(f"{dt.fromtimestamp(got, KST):%m월 %d일 %H:%M:%S} 기준, 환율 {fx:,.1f}원. 모은 수량은 미국 장이 끝난 날마다 그날 가격으로 어림해 더한 것이라 증권사 앱과 조금 다를 수 있어요. "
               "배당금은 미국 세금 15%를 뺀 어림값이에요. 매주 주는 종목은 들어오는 날에, 다른 종목은 배당락일에 더해서 실제 입금은 며칠 뒤일 수 있어요. "
               "원화 금액은 모두 지금 환율로 바꾼 것이라 환율로 생긴 손익은 들어 있지 않아요."
               + (f" 시세가 없는 종목은 합계에서 뺐어요: {', '.join(miss)}." if miss else "") + (f" 모은 수량을 아직 못 더한 종목: {', '.join(lost)}." if lost else ""))

def us_tab():
    if len(MY_PASSWORD) < 6 or not GIST_TOKEN:
        st.info("먼저 '한국'에서 비밀번호와 저장 공간을 연결해 주세요.")
        return
    if login("us"):
        edit_us()
        show_us()
        paste_box()

def copy_button():
    """전체 합계를 복사하는 버튼. 숫자는 아래 show_live가 화면에 숨겨 둔 글에서 읽어 늘 최신"""
    frame("""<style>body{margin:0}button{width:100%;height:44px;border-radius:12px;border:1px solid #94a3b877;background:#c9a866;color:#17130a;font:600 15px sans-serif}button.ok{background:#1b7f55}</style>
<button id="b">자산노트에 넣을 숫자 복사</button><script>
const b=document.getElementById('b'),say=(t,c)=>{b.textContent=t;b.className=c;setTimeout(()=>{b.textContent='자산노트에 넣을 숫자 복사';b.className=''},4000)};
b.onclick=async()=>{let t='';try{t=[...parent.document.querySelectorAll('.for-note')].map(e=>e.textContent.trim()).filter(Boolean).pop()||''}catch{}
 if(!t)return say('시세를 받는 중이에요. 잠시 뒤 다시 눌러 주세요','');
 const a=document.createElement('textarea');a.value=t;a.readOnly=true;a.style='position:fixed;top:0;opacity:0;font-size:16px';document.body.append(a);a.focus();a.select();a.setSelectionRange(0,t.length);
 let done=false;try{done=document.execCommand('copy')}catch{}a.remove();
 if(!done)try{await navigator.clipboard.writeText(t);done=true}catch{}
 say(done?'복사했어요. 자산노트에 붙여넣으세요':'복사하지 못했어요. 다시 눌러 주세요',done?'ok':'')};
</script>""", 46)

def my_stocks_tab():
    if len(MY_PASSWORD) < 6:
        st.warning("먼저 비밀번호를 정해 주세요. 이 주소를 아는 사람이 내 종목을 볼 수 없게 막아 줘요.")
        st.code('MY_PASSWORD = "6자 이상으로 직접 정한 비밀번호"\nMY_STOCKS = """\n종목명, 코드, 수량, 평균매수가, 계좌\n"""', language="toml")
        return
    if not login("my"):
        return
    way_button(True)
    edit_stocks()
    keep_signs()
    if NOTE_URL:
        keep_note(NOTE_URL)
    if not NOTE_URL or note_box()["err"]:  # 저절로 보내므로 못 보낼 때만 복사 버튼을 보임
        copy_button()
    show_live()
    bulk_box()
    way_button(False)
    change_password()

MENU = ["관심종목", "내 주식", "실시간 조회", "수급", "BB3+MACD", "음양", "신음양", "급등", "거래대금"]

@st.cache_resource
def name_box(us):
    return {"list": [], "time": 0.0, "tried": 0.0, "busy": False, "lock": threading.Lock()}

def search_names(us):
    """조회 칸에 넣을 ["종목명 · 코드"]. 파일이 커서 뒤에서 받아 두고 화면은 기다리지 않게. 하루에 한 번 새로 받음"""
    box = name_box(us)
    with box["lock"]:
        start = not box["busy"] and time.time() - box["time"] > 20 * 3600 and time.time() - box["tried"] > 20
        if start:
            box.update(busy=True, tried=time.time())
    if start:
        def work():
            try:
                if us:
                    codes = load_us_codes()
                    first = [f"{k} · {v}" for k, v in US_FAMOUS.items() if v in codes]
                    done = set(US_FAMOUS.values())
                    names = first + sorted(f"{v[1]} · {k}" for k, v in codes.items() if k not in done)
                else:
                    names = sorted(f"{k} · {v}" for k, v in load_codes().items())
                if names:
                    box.update(list=names, time=time.time())
            except Exception:
                pass  # 20초 뒤에 다시
            finally:
                box["busy"] = False
        threading.Thread(target=work, daemon=True).start()
    return box["list"]

VOWELS = str.maketrans({"\u1162": "\u1166", "\u1164": "\u1168", "\u116b": "\u1170", "\u116c": "\u1170"})  # ㅐ=ㅔ, ㅒ=ㅖ, ㅙ=ㅞ, ㅚ=ㅞ

def sound(text):
    """소리가 같은 글자를 하나로. 애코프로와 에코프로를 같게 봄"""
    return unicodedata.normalize("NFD", flat(text)).translate(VOWELS)

@st.cache_data(ttl=3600, show_spinner=False, max_entries=4)
def sound_list(names):
    return [(sound(x.rsplit(" · ", 1)[0]), x) for x in names]

def near_names(us, text):
    """적은 글자와 비슷한 종목들. 똑같은 것, 그 글자로 시작하는 것, 들어 있는 것, 조금 틀린 것 차례. (목록, 첫째가 똑같은지)"""
    names, key = search_names(us), sound(text)
    if not key or not names:
        return [], False
    rows = sound_list(tuple(names))
    same = [x for k, x in rows if k == key or x.rsplit(" · ", 1)[1] == text.strip().upper()]
    head = sorted((x for k, x in rows if k.startswith(key) and x not in same), key=len)
    has = sorted((x for k, x in rows if key in k and x not in same and x not in head), key=len)
    out = same + head + has
    if not out:
        close = difflib.get_close_matches(key, [k for k, _ in rows], 6, 0.75)
        out = [x for c in close for k, x in rows if k == c]
    return list(dict.fromkeys(out))[:8], bool(same)

def typed_name(us, text, key):
    """목록에 없는 글자를 적었을 때 비슷한 종목으로 바꿈. 여럿이면 고르게 함"""
    if " · " in text:
        return text
    found, same = near_names(us, text)
    if not found:
        st.caption(f"'{text}'와(과) 비슷한 종목을 찾지 못했어요. 이름을 다시 확인해 주세요.")
        return None
    if len(found) == 1:
        return found[0]
    return st.pills(f"'{text}' 찾은 종목. 눌러서 고르세요", found, default=found[0] if same else None, key=f"{key}_{text}")

def pick_box(make, *args, **kw):
    """목록에 없는 글자도 적을 수 있는 칸. 옛날 Streamlit이면 목록에서만 고름"""
    try:
        return make(*args, accept_new_options=True, **kw)
    except TypeError:
        return make(*args, **kw)

def search_code(us, text):
    """고른 글자 -> (코드, 이름)"""
    name, code = text.rsplit(" · ", 1)
    if us:
        return f"US:{load_us_codes()[code][0]}:{code}", name
    return code, name

@st.fragment(run_every=10)
def search_result(us, code, name):
    where = "ufind" if us else "find"
    p = (live_prices((code,), where) or {}).get(code, (None, 0))[0]
    result_cards(where, [{"code": code, "name": name, "price": p["price"] if p else 0, "pct": p["pct"] if p else 0, "none": not p,
                          "sub": code.split(":")[-1] if p else "시세를 받는 중이에요"}])

def search_pick(us):
    """종목 조회 칸. 고르면 시세와 차트가 바로 펼쳐짐"""
    where = "ufind" if us else "find"
    names = search_names(us)
    if not names:
        st.selectbox("종목 조회", [], index=None, placeholder="🔍 종목 이름을 준비하는 중이에요", disabled=True, key=f"{where}_wait", label_visibility="collapsed")
        return
    def chosen():
        st.session_state[f"{where}_new"] = True
    text = pick_box(st.selectbox, "종목 조회", names, index=None, placeholder="🔍 종목 조회 (예: " + ("엔비디아, NVDA)" if us else "삼성전자, 005930)"),
                        key=f"{where}_text", on_change=chosen, label_visibility="collapsed")
    new = st.session_state.pop(f"{where}_new", False)
    text = typed_name(us, text, f"{where}_near") if text else None
    if text:
        code, name = search_code(us, text)
        if new:
            solo_open({"code": code, "name": name}, where)
        search_result(us, code, name)

def search_box(us):
    ready = bool(search_names(us))
    with keyed(f"search_{'us' if us else 'kr'}"):
        st.fragment(search_pick, run_every=None if ready else 4)(us)

# ═══════════════════════════════════════════════════════════
#   관심종목: 섹터별로 나눠 보고 실시간 시세와 종합 신호를 같이 봄
# ═══════════════════════════════════════════════════════════
WATCH_SECTORS = {
    "2차전지": "LG에너지솔루션|삼성SDI|포스코퓨처엠|에코프로비엠|에코프로|SKC|엘앤에프|이수스페셜티케미컬|롯데에너지머티리얼즈|에코프로머티|대주전자재료|코스모신소재|나노신소재|비츠로셀|후성|SK아이이테크놀로지|삼아알미늄|레이크머티리얼즈|LS머트리얼즈|세방전지|피엔티|금양|포스코엠텍|에코프로에이치엔|솔루스첨단소재|천보|코스모화학|상신이디피|성일하이텍|이수화학|동화기업|필에너지|강원에너지|한농화성|신성에스티|덕산테코피아|미래나노텍|신흥에스이씨|이랜텍|엔켐|더블유씨피|켐트로스|조일알미늄|엠플러스|윤성에프앤씨|파워로직스|하나기술|원익피앤이|파워넷|티에스아이|탑머티리얼|레몬|이브이첨단소재|새빗켐|중앙첨단소재|에이프로|나라엠앤디|리튬포어스|피엔에이치테크|민테크|대보마그네틱|하이드로리튬",
    "반도체": "삼성전자|SK하이닉스|SK스퀘어|한미반도체|주성엔지니어링|이수페타시스|리노공업|심텍|대덕전자|이오테크닉스|원익IPS|HPSP|피에스케이홀딩스|DB하이텍|피에스케이|ISC|원익홀딩스|한화비전|케이씨텍|한솔케미칼|테스|티씨케이|티에스이|솔브레인|코리아써키트|제주반도체|파두|고영|동진쎄미켐|유진테크|SFA반도체|하나마이크론|태성|와이씨|두산테스나|파크시스템스|테크윙|기가비스|티엘비|브이엠|엑시콘|코미코|솔브레인홀딩스|하나머티리얼즈|해성디에스|디아이|GST|선익시스템|샘씨엔에스|티에프이|에스앤에스텍|미코|에스에이엠티|예스티|원익QnC|프로텍|에프에스티|필옵틱스|이엔에프테크놀로지|네오셈|세미파이브|인텍플러스|엘티씨|네패스|매커스|가온칩스|뉴파워프라즈마|월덱스|LX세미콘|덕산하이메탈|한양디지텍|에스티아이|사피엔반도체|에이팩트|넥스틴|싸이맥스|엠케이전자|유니셈|디아이티|칩스앤미디어|에이디테크놀로지|한솔아이원스|오픈엣지테크놀로지|저스템|큐알티|펨트론|미래반도체|에이직랜드|미래산업|케이엔제이|LB세미콘|텔레칩스|아이티엠반도체|씨앤지하이테크|아나패스|퀄리타스반도체|어보브반도체|디엔에프|오로스테크놀로지|자람테크놀로지|제너셈|에이엘티|세미티에스|알파칩스|아이엠티|윈팩|러셀|시그네틱스|아이에스티이|한울반도체|램테크놀러지",
    "전자부품·디스플레이": "삼성전기|LG전자|LG이노텍|LG디스플레이|서진시스템|제이앤티씨|성호전자|SFA|삼화콘덴서|비에이치|디케이티|KH바텍|덕산네오룩스|서울반도체|자화전자|타이거일렉|PI첨단소재|드림텍|광전자|PS일렉트로닉스|이녹스첨단소재|오킨스전자|엠씨넥스|파인엠텍|삼영전자|나무가|아모텍|AP시스템|모베이스전자|파트론|그린광학|아바코|제일일렉트릭|인터플렉스|아남전자|센서뷰|한국전자인증|빛샘전자|코아시아|아비코전자|피제이전자|써니전자|덕우전자|아진전자부품|상신전자|삼화전자|위너스일렉|캠시스|해성옵틱스|성우전자|성문전자|한국전자홀딩스",
    "전기·전력": "두산에너빌리티|LS ELECTRIC|효성중공업|HD현대일렉트릭|한국전력|LS|가온전선|산일전기|대한전선|한전기술|일진전기|대한광통신|LS에코에너지|한전KPS|우리기술|비에이치아이|LS마린솔루션|대원전선|제룡전기|일진홀딩스|한전산업|보성파워텍|서호전기|우진|삼화전기|지투파워|데스틴파워|오르비텍|일진파워|티씨머티리얼즈|제룡산업|금양그린파워|계양전기|세명전기|금호전기|우진엔텍|선도전기|에너토크|광명전기|서전기전|피앤씨테크",
    "에너지·신재생": "한화솔루션|OCI홀딩스|한국가스공사|씨에스윈드|두산퓨얼셀|SK가스|SK이터닉스|HD현대에너지솔루션|지역난방공사|비나텍|SK오션플랜트|SNT에너지|삼천리|E1|지엔씨에너지|OCI|SGC에너지|태웅|일진하이솔루스|서울가스|유니슨|대명에너지|신성이엔지|대성에너지|태양금속|범한퓨얼셀|메가스터디|경동도시가스|씨에스베어링|인천도시가스|삼기에너지솔루션즈|동국S&C|태양|지에스이|SH에너지화학|파루|에스에너지",
    "자동차": "현대차|기아|현대모비스|현대오토에버|한국타이어앤테크놀로지|한온시스템|DN오토모티브|에스엘|HL만도|롯데렌탈|한국앤컴퍼니|금호타이어|현대위아|SNT모티브|한국단자|넥센타이어|KG모빌리티|성우하이텍|명신산업|HL홀딩스|서연이화|대원강업|화신|네오오토|피에이치에이|KG모빌리티플랫폼|DH오토넥스|서연|코리아에프티|모트렉스|도이치모터스|엠에스오토텍|삼보모터스|아진산업|인지컨트롤스|디와이피엔에프|에코플라스틱|센코|동원모빌리티|코닉오토메이션|새론오토모티브|우리산업|퓨런티어|상신브레이크|에이텍모빌리티|평화산업|KB오토시스|영화금속|DH오토리드|서진오토모티브|유라클|DH오토웨어|씨티알모빌리티|오토앤|성창오토텍",
    "조선·해운": "HD현대중공업|HMM|HD한국조선해양|한화오션|삼성중공업|HD현대마린솔루션|팬오션|한화엔진|대한조선|HD현대마린엔진|HJ중공업|한국카본|태광|STX엔진|대한해운|성광벤드|세진중공업|하이록코리아|동성화인텍|현대힘스|흥아해운|인화정공|KSS해운|오리엔탈정공|조선내화|케이에스피|조선선재|일승|동방|삼영엠텍|디지틀조선|STX그린로지스",
    "방산·우주": "한화에어로스페이스|한화시스템|한국항공우주|LIG디펜스앤에어로스페이스|현대로템|스피어|풍산|쎄트렉아이|에이치브이엠|인텔리안테크|SNT다이내믹스|아이쓰리시스템|엠앤씨솔루션|비츠로테크|퍼스텍|AP위성|이노스페이스|컨텍|대양전기공업|켄코아에어로스페이스|하나에어로|우주일렉트로|나라스페이스테크놀로지|제노코|루미르|빅텍|웨이비스|한일단조|휴니드|코츠테크놀로지|스페코",
    "로봇·기계": "레인보우로보틱스|두산밥캣|HD건설기계|로보티즈|두산로보틱스|삼현|현대엘리베이터|에스피지|현대무벡스|신성델타테크|하이젠알앤엠|클로봇|휴림로봇|유일로보틱스|로보스타|SNT홀딩스|전진건설로봇|뉴로메카|에이엘로봇|엔젤로보틱스|에스비비테크|씨메스로보틱스|티로보틱스|유진로봇|빅웨이브로보틱스|메카로|한선엔지니어링|케이엔알시스템|스맥|진성티이씨|이랜시스|라온로보틱스|코스모로보틱스|나우로보틱스|삼익THK|티엑스알로보틱스|HT로보틱스|한진중공업홀딩스|화신정공|코윈로보틱스|세원정공|앤로보틱스|알에스오토메이션|대동|디와이파워|제닉스로보틱스|화천기계|아이로보틱스|피앤에스로보틱스|로보로보|엠엑스로보틱스|한신기계|화천기공|TPC로보틱스|제이스로보틱스|해성에어로보틱스|푸른로보틱스|탑엔지니어링|벡트로보틱스|에쓰씨엔지니어링|서암기계공업|포인트엔지니어링|오리엔트정공|참엔지니어링|LSK아이로봇|이삭엔지니어링|한국정밀기계",
    "바이오·제약": "삼성바이오로직스|셀트리온|알테오젠|삼성에피스홀딩스|SK바이오팜|한미약품|유한양행|삼천당제약|보로노이|한미사이언스|HLB|한올바이오파마|에이비엘바이오|SK바이오사이언스|올릭스|펩트론|리가켐바이오|메지온|휴젤|파마리서치|셀트리온제약|에스티팜|케어젠|클래시스|디앤디파마텍|녹십자|네이처셀|에임드바이오|씨젠|HK이노엔|큐리옥스바이오시스템즈|프로티나|대웅제약|오스코텍|엘앤씨바이오|루닛|대웅|알지노믹스|코오롱티슈진|종근당|씨어스|큐리언트|차바이오텍|지투지바이오|보령|에스디바이오센서|동아제약|지아이이노베이션|리브스메드|현대바이오|코미팜|JW중외제약|명인제약|인바디|메디톡스|파미셀|온코닉테라퓨틱스|토모큐브|SFA넥셀|앱클론|에이프릴바이오|티앤엘|로킷헬스케어|바이오노트|삼양바이오팜|신풍제약|일동제약|페니트리움바이오|오름테라퓨틱|쓰리빌리언|부광약품|젬백스|메디포스트|덴티움|큐로셀|광동제약|동아에스티|원텍|서울바이오시스|HLB제약|유바이오로직스|툴젠|마크로젠|바이넥스|아이엠바이오로직스|바이오비쥬|신라젠|에스엠벡셀|유나이티드제약|바텍|엔케이젠바이오텍코리아|삼진제약|바디텍메드|에스바이오메딕스|휴메딕스|HLB생명과학|넥스트바이오메디컬|바이오니아|GC메디아이|인투셀|바이오플러스|HEM파마|현대약품|프레스티지바이오파마|인피니트헬스케어|와이바이오로직스|비보존 제약|환인제약|듀켐바이오|휴온스|강스템바이오텍|지씨셀|로젠|바이오다인|아스테라시스|대원제약|카나프테라퓨틱스|덕양에너젠|한스바이오메드|메디아나|대화제약|이연제약|삼일제약|이지바이오|엠에스바이오|동방메디컬|경동제약|대한약품|안트로젠|하나제약|동화약품|이수앱지스|아리바이오랩|안국약품|쎌바이오텍|일양약품|제일약품|바이오솔루션|압타바이오|소마젠|JW신약|영진약품|메드팩토|경보제약|티움바이오|삼성제약|메타바이오메드|현대바이오랜드|아리바이오홀딩스|뷰노|제일파마홀딩스|NH농우바이오|세운메디칼|파로스아이바이오|옵투스제약|시지메드텍|동구바이오제약|박셀바이오|이지케어텍|동성제약|엑세스바이오|HLB테라퓨틱스|제넥신|엘앤케이바이오|킵스파마|한국파마|위더스제약|티앤알바이오팹|이엔셀|아미코젠|삼아제약|선진뷰티사이언스|바이젠셀|신일제약|중앙백신|셀루메드|테라젠이텍스|프레스티지바이오로직스|차AI헬스케어|리메드|하이텍팜|부광유니파마|오가노이드사이언스|레메디|테라사이언스|아이큐어|바로팜|바이오톡스텍|테라뷰|인트론바이오|제이엘케이|SCL사이언스|인벤테라|대한뉴팜|삼익제약|팜젠사이언스|테고사이언스|씨티씨바이오|폴라리스AI파마|국제약품|바이오에프디엔씨|선바이오|싸이토젠|오상헬스케어|팬젠|종근당바이오|CMG제약|레이|옵티팜|신신제약|셀바이오휴먼텍|셀바스헬스케어|바이오스마트|고바이오랩|유유제약|츌립앤사이언스|HLB바이오스텝|화일약품|HLB제넥스|알피바이오|딥노이드|진양제약|제이투케이바이오|일신바이오|오리엔트바이오|CJ 바이오사이언스|원바이오젠|쿼드메디슨|인바이오젠|리센스메디컬|서린바이오|한컴라이프케어|엑시큐어하이트론|진바이오텍|유니온바이오메트릭스|셀로맥스사이언스|에이프로젠|에이치엘사이언스|카이노스메드|명문제약|유틸렉스|고려제약|경남제약|비씨월드제약|에이프로젠바이오로직스|레몬헬스케어|세니젠|제이피아이헬스케어|세종메디칼|프리시젼바이오|우리바이오|에스엘에스바이오|풍전약품|티에스넥스젠|알리코제약|콜마바이오텍|엔바이오니아|텔콘RF제약|바이오포트|티디에스팜|씨유메디칼|메타케어|우듬지팜|애드바이오텍|서울제약|신테카바이오|메디앙스|인바이오|루멘스바이오스|미디어젠|전진바이오팜|엔젠바이오|에스지헬스케어|라메디텍|크린앤사이언스|조아제약|케이바이오랩스|프롬바이오|베셀|바이오인프라|케이엠제약",
    "화장품·패션": "에이피알|아모레퍼시픽|코스맥스|LG생활건강|영원무역|한국콜마|영원무역홀딩스|F&F|아모레퍼시픽홀딩스|실리콘투|미스토홀딩스|달바글로벌|코스메카코리아|펌텍코리아|F&F홀딩스|LF|브이티|네오팜|한섬|콜마홀딩스|신세계인터내셔날|제이에스코퍼레이션|일신방직|한세실업|애경산업|한국화장품제조|마녀공장|잇츠한불|콜마비앤에이치|씨앤씨인터내셔널|에이블씨엔씨|클리오|잉글우드랩|아이패밀리에스씨|토니모리|한국화장품|화승엔터프라이즈|오가닉티코스메틱|삐아|대한방직|뷰티스킨|본느|리더스코스메틱|패션플랫폼|신라섬유",
    "인터넷·소프트웨어": "NAVER|삼성에스디에스|카카오|LG씨엔에스|안랩|포스코DX|NHN|다우기술|엔키화이트햇|NICE평가정보|다우데이타|케이아이엔엑스|엑스게이트|지니언스|코나아이|가비아|NHN KCP|카페24|노타|아이티센글로벌|한국정보인증|드림시큐리티|SOOP|쿠콘|나이스정보통신|롯데이노베이트|헥토파이낸셜|라온시큐어|슈어소프트테크|아이티켐|KG이니시스|지어소프트|셀바스AI|신세계 I&C|솔트룩스|갤럭시아머니트리|엠로|코난테크놀로지|KG에코솔루션|플리토|폴라리스오피스|에스피소프트|로체시스템즈|파수AI|효성ITX|HB솔루션|고려신용정보|핑거|샌즈랩|웹케시|이스트소프트|링크솔루션|와이투솔루션|현대이지웰|아이티센엔텍|탑런토탈솔루션|포커스에이아이|비트컴퓨터|폴라리스AI|마음AI|아이티센씨티에스|인지소프트|데이타솔루션|모델솔루션|SKAI|서울평가정보|싸이닉솔루션|알체라|한국컴퓨터|페이퍼코리아|대창솔루션|무림페이퍼|토탈소프트|액토즈소프트|씨케이솔루션|SGA솔루션즈|시큐레터|아이티센피엔에스|뉴엔AI|한싹|에이테크솔루션|인성정보|다이나믹솔루션|모니터랩|코어라인소프트|시선AI|사이냅소프트|시큐브|엠젠솔루션|소프트캠프|오브젠|한국첨단솔루션|지란지교시큐리티|영림원소프트랩|에이아이코리아|바이브컴퍼니|한국정보공학|한빛소프트|타임X AI|키네마스터|엠아이큐브솔루션|소프트센|비큐AI|아이티아이즈|에이전트AI|크라우드웍스|알파AI|투비소프트|모아데이타",
    "게임·엔터": "크래프톤|하이브|NC|넷마블|에스엠|펄어비스|제일기획|JYP Ent.|시프트업|카카오게임즈|더블유게임즈|와이지엔터테인먼트|CJ ENM|스튜디오드래곤|CJ CGV|이노션|위메이드|넥슨게임즈|디어유|웹젠|네오위즈|컴투스|SBS|아이스크림미디어|SAMG엔터|키다리스튜디오|KT나스미디어|버킷스튜디오|데브시스터즈|고스트스튜디오|큐브엔터|쇼박스|대원미디어|엠게임|TJ미디어|디앤씨미디어|인크로스|조이시티|영화테크|초록뱀미디어|웨이브일렉트로|컴투스홀딩스|SM C&C|KT지니뮤직|피스피스스튜디오|팬스타엔터프라이즈|NEW|자이언트스텝|에프엔씨엔터|팬엔터테인먼트|스튜디오쏠쏠|스튜디오미르|콘텐트리중앙|키이스트|스튜디오삼익|블리츠웨이엔터테인먼트|덱스터|우리엔터프라이즈|티엔엔터테인먼트|에이스토리|밸로프",
    "금융": "삼성생명|KB금융|신한지주|하나금융지주|삼성화재|메리츠금융지주|우리금융지주|기업은행|미래에셋증권|DB손해보험|카카오뱅크|NH투자증권|한국금융지주|삼성증권|키움증권|삼성카드|카카오페이|JB금융지주|BNK금융지주|현대해상|한화생명|미래에셋생명|서울보증보험|iM금융지주|코리안리|신영증권|케이뱅크|미래에셋벤처투자|대신증권|한화투자증권|한화손해보험|교보증권|롯데손해보험|유안타증권|아주IB투자|부국증권|인카금융서비스|현대차증권|SK증권|DB증권|유진투자증권|우리기술투자|제주은행|LS증권|스틱인베스트먼트|한양증권|한국자산신탁|다올투자증권|한국토지신탁|한국캐피탈|DSC인베스트먼트|흥국화재|SV인베스트먼트|유화증권|푸른저축은행|경동인베스트|LB인베스트먼트|스톤브릿지벤처스|상상인증권|에이티넘인베스트|HB인베스트먼트|SBI인베스트먼트|TS인베스트먼트|코리아에셋투자증권|대성창투|큐캐피탈|메이슨캐피탈|에스케이증권제14호기업인수목적",
    "화학·정유": "LG화학|SK이노베이션|S-Oil|KCC|금호석유화학|롯데케미칼|효성티앤씨|코오롱인더|태광산업|롯데정밀화학|HS효성첨단소재|SK케미칼|미원에스씨|미원상사|대한유화|한국쉘석유|TKG휴켐스|애경케미칼|유니드|남해화학|미원화학|국도화학|송원산업|율촌화학|KPX케미칼|HS효성|LX하우시스|미창석유|동성케미컬|경농|티케이케미칼|노루페인트|진양화학|흥구석유|한솔홀딩스|미원홀딩스|효성화학|한국석유|그린케미칼|진양폴리|영보화학|태경비케이|동일고무벨트|제이씨케미칼|태경케미컬|조비|조광페인트|보원케미칼|한일화학|에스폴리텍",
    "철강·소재": "POSCO홀딩스|고려아연|포스코인터내셔널|현대제철|세아베스틸지주|LX인터내셔널|DK센텔리안|제이에스링크|동원시스템즈|영풍|세아제강지주|풍산홀딩스|동국제강|KG스틸|고려제강|한국철강|세아제강|대한제강|TCC스틸|포스코스틸리온|넥스틸|삼미금속|현대비앤지스틸|KBI메탈|휴스틸|대창단조|한국주철관|노바텍|동국씨엠|남선알미늄|이구산업|금강철강|황금에스티|NI스틸|대창|신스틸|아주스틸|에스와이스틸텍|DSR제강|삼현철강|한일철강|동일금속|하이스틸|피제이메탈|경남스틸|서원|포메탈|유니온머티리얼|문배철강|대창스틸|대양금속|서연탑메탈|부국철강|화인베스틸|대동스틸|동일제강|한주라이트메탈|대호특수강|동일스틸럭스|대동금속|대원화성",
    "건설": "삼성E&A|현대건설|대우건설|GS건설|DL이앤씨|IPARK현대산업개발|한일시멘트|경동나비엔|한샘|삼표시멘트|태영건설|금호건설|아이에스동서|서희건설|아세아시멘트|자이에스앤디|계룡건설|삼부토건|코오롱글로벌|한미글로벌|동원개발|성신양회|도화엔지니어링|국보디자인|동부건설|한신공영|SG|아이앤씨|KCC건설|HS화성|현대리바트|에스와이|HL D&I|블랙야크아이앤씨|까뮤이앤씨|서한|삼호개발|남광토건|동신건설|일성건설|특수건설|유신|희림|남화토건|케이앤에스아이앤씨|SGC E&C|우원개발|상지건설|블루산업개발|신원종합개발|KD|범양건영",
    "음식료": "KT&G|삼양식품|오리온|CJ제일제당|동서|농심|동원산업|오리온홀딩스|하림지주|오뚜기|롯데웰푸드|하이트진로|롯데칠성|빙그레|현대그린푸드|대상|농심홀딩스|삼양사|삼양홀딩스|대상홀딩스|풀무원|이지홀딩스|수산인더스트리|하림|매일유업|CJ프레시웨이|남양유업|대한제당|사조대림|무학|교촌에프앤비|사조산업|선진|현대사료|노바렉스|대한제분|사조씨푸드|에스앤디|해태제과식품|팜스토리|샘표식품|수산세보틱스|샘표|팜스코|크라운제과|한일사료|수산아이앤티|CJ씨푸드|국순당|푸드웰|서울식품|삼진식품|윙입푸드|마니커|보해양조|푸드나무|체리부로|동원수산|우양|대산F&B",
    "유통·생활": "코웨이|에스원|강원랜드|신세계|BGF리테일|현대지에프홀딩스|롯데쇼핑|이마트|GS리테일|현대백화점|호텔신라|SK네트웍스|쿠쿠홀딩스|파라다이스|롯데관광개발|BGF|쿠쿠홈시스|메가스터디교육|하나투어|GKL|신대양제지|아이센스|광주신세계|아세아제지|골프존|모두투어|한솔제지|지누스|롯데하이마트|대림제지|한국가구|한국제지|웅진씽크빅|비상교육|신일전자|노랑풍선|삼정펄프|스마트레이더시스템|대교|깨끗한나라|이월드|위닉스|참좋은여행|모나리자|한창제지|대구백화점",
    "통신": "SK텔레콤|KT|LG유플러스|RFHIC|케이엠더블유|RF머트리얼즈|쏠리드|삼지전자|오이솔루션|빛과전자|한국정보통신|옵티코어|에치에프알|LS네트웍스|AJ네트웍스|스카이라이프|유비쿼스|에이스테크|우리넷|세종텔레콤|RF시스템즈|다산네트웍스|LG헬로비전|코위버|머큐리|와이어블|이상네트웍스|서울전자통신|대신정보통신|기산텔레콤|삼화네트웍스",
    "운송·항공": "현대글로비스|한진칼|대한항공|아시아나항공|CJ대한통운|제주항공|진에어|한국공항|천일고속|에어부산|한진|트리니티항공|세방|세나테크놀로지|선광|KCTC|동양고속|글로벌테크놀로지|한솔로지스틱스|아이빔테크놀로지|인터지스|케이피항공산업|하이즈항공|티웨이홀딩스|로지시스|유진테크놀로지",
    "리츠·부동산": "맥쿼리인프라|SK리츠|KB발해인프라|롯데리츠|한화리츠|신한알파리츠|ESR켄달스퀘어리츠|맵스리얼티|삼성FN리츠|코람코라이프인프라리츠|제이알글로벌리츠|신한서부티엔디리츠|해성산업|이지스밸류플러스리츠|KB스타리츠|대신밸류리츠|디앤디플랫폼리츠|이리츠코크렙|SK디앤디|NH올원리츠|이지스레지던스리츠|NH프라임리츠|케이탑리츠|미래에셋맵스리츠|신한글로벌액티브리츠|미래에셋글로벌리츠|마스턴프리미어리츠",
    "지주회사": "삼성물산|SK|LG|HD현대|두산|GS|한화|CJ|롯데지주|효성|SK디스커버리|HDC|DL|LX홀딩스|한화머시너리앤서비스홀딩스|세아홀딩스|한일홀딩스|녹십자홀딩스|심텍홀딩스|골프존홀딩스|KISCO홀딩스|아세아|KPX홀딩스|동국홀딩스|유수홀딩스|코오롱|JW홀딩스|KG케미칼|노루홀딩스|진양홀딩스|종근당홀딩스|CR홀딩스|엘브이엠씨홀딩스|하이트진로홀딩스|한세예스24홀딩스|아이디스홀딩스|유비쿼스홀딩스|매일홀딩스|네오위즈홀딩스|현대코퍼레이션홀딩스|대성홀딩스|웅진|AK홀딩스|CS홀딩스|티와이홀딩스|성창기업지주|크라운해태홀딩스|더네이쳐홀딩스|이건홀딩스|일동홀딩스|신송홀딩스|SJM홀딩스|지구홀딩스|평화홀딩스|제이스코홀딩스|우리산업홀딩스|큐로홀딩스|비케이홀딩스|KC그린홀딩스"}
WATCH_US = {"반도체": "NVDA AVGO AMD TSM MU ASML INTC QCOM ARM SMH SOXX SOXL AMAT LRCX KLAC MRVL TXN", "인터넷·소프트웨어": "AAPL MSFT GOOGL GOOG AMZN META PLTR ORCL CRM NFLX ADBE NOW SNOW CRWD IBM IONQ", "자동차": "TSLA GM F TM", "바이오·제약": "LLY JNJ PFE NVO MRK ABBV UNH AMGN", "금융": "BRK/B JPM V MA BAC GS MS COIN HOOD", "에너지·신재생": "XOM CVX GEV VST CEG OKLO SMR FSLR", "음식료": "KO PEP MCD MO", "유통·생활": "WMT COST SBUX NKE DIS HD", "방산·우주": "LMT RTX NOC RKLB SPCX BA", "리츠·부동산": "O AMT PLD VICI"}
WATCH_KINDS = [*WATCH_SECTORS, "ETF", "기타"]

@st.cache_resource
def watch_names():
    return {flat(n): g for g, names in WATCH_SECTORS.items() for n in names.split("|")}, {t: g for g, v in WATCH_US.items() for t in v.split()}

def watch_sector(code, name):
    """종목의 섹터. 모르면 증권사가 정한 업종, 그것도 없으면 기타"""
    kr, usa = watch_names()
    if ":" in code:
        sym = code.split(":")[-1]
        return usa.get(sym) or ("ETF" if re.search(r"ETF|FUND|TRUST|일드맥스|S&P|나스닥|커버드콜|국채|\([A-Z]{3,5}\)$", name.upper()) else "기타")
    if re.match(r"(TIGER|KODEX|ACE|RISE|SOL|PLUS|HANARO|KIWOOM|KOSEF|TIMEFOLIO|1Q)\s", name.upper()):
        return "ETF"
    return kr.get(flat(name)) or sector_info(code)[0] or "기타"

@st.cache_resource
def watch_box():
    return {"list": None, "sign4": {}, "busy": False, "tried": 0.0, "lock": threading.Lock()}

def watch_load():
    """[{code, name, sec, want, memo}]"""
    load_rows()
    state, box = store_state(), watch_box()
    if box["list"] is None:
        files = _github("GET", f"/gists/{state['id']}")["files"] if state["id"] else {}
        try:
            box["list"] = json.loads(_box().decrypt(files["watch.txt"]["content"].encode())) if "watch.txt" in files else []
        except StoreError:
            raise
        except Exception:
            raise StoreError("저장된 관심종목을 열지 못했어요. 잠시 뒤 다시 해 주세요.")
    return [dict(x) for x in box["list"]]

def watch_save(items):
    if not store_state()["id"]:
        save_rows(load_rows()[0])
    box = watch_box()
    with box["lock"]:
        text = _box().encrypt(json.dumps(items, ensure_ascii=False).encode()).decode()
        _github("PATCH", f"/gists/{store_state()['id']}", json={"files": {"watch.txt": {"content": text}}})
        box["list"] = items

def watch_put(items, message):
    try:
        watch_save(items)
    except StoreError as e:
        st.error(str(e))
        return
    st.session_state.update(watch_said=message, watch_no=st.session_state.get("watch_no", 0) + 1)
    st.rerun()

def watch_lights(codes):
    """{코드: 종합 신호}. 가진 것을 바로 돌려주고 오래된 것은 뒤에서 새로 계산"""
    box = watch_box()
    box.setdefault("sign4", {})  # 90일로 계산한 옛날 값은 쓰지 않음
    old = [c for c in codes if time.time() - box["sign4"].get(c, (0, None))[0] > 900]
    with box["lock"]:
        start = old and not box["busy"] and time.time() - box["tried"] > 5
        if start:
            box.update(busy=True, tried=time.time())
    if start:
        def work():
            try:
                client = get_kis_client()
                if client.authenticate():
                    for c in old:
                        rows = long_chart(client, c)
                        if rows:
                            y = light_one(rows) or {}
                            if len(rows) >= 125:
                                done = closed_days(rows)
                                y["calm"] = done[-1]["close"] > sum(z["close"] for z in done[-120:]) / 120
                                if c in ("069500", "US:AMS:SPY"):  # 차트에서 날마다 시장이 위였는지 보이게
                                    end = [z["close"] for z in done]
                                    y["days"] = ";".join(f"{z['date'][2:]}{int(z['close'] > sum(end[i - 119:i + 1]) / 120)}" for i, z in enumerate(done) if i >= 119)
                            box["sign4"][c] = (time.time(), y)
                        time.sleep(0.06)
            finally:
                box["busy"] = False
        threading.Thread(target=work, daemon=True).start()
    return {c: box["sign4"][c][1] for c in codes if c in box["sign4"]}

@st.fragment(run_every=5)
def market_feed(key, us):
    """차트가 읽어 갈 시장의 120일선 위·아래. 아직 계산 전이면 비어 있다가 저절로 채워짐"""
    index = "US:AMS:SPY" if us else "069500"
    days = (watch_lights((index,)).get(index) or {}).get("days", "")
    st.markdown(f"<span class='ck{key}' style='display:none'>{days}</span><i class='solo_hide'></i>", unsafe_allow_html=True)

def watch_star(x):
    """차트 화면의 관심종목 넣기·빼기 단추. 비밀번호를 넣은 사람에게만 보임"""
    if not GIST_TOKEN or st.session_state.get("my_ok") != login_box()["round"]:
        return
    try:
        items = watch_load()
    except StoreError:
        return
    have = any(y["code"] == x["code"] for y in items)
    with keyed(f"starbox_{x['code'].replace(':', '_').replace('/', '_')}"):
        hit = st.button("★ 관심" if have else "☆ 관심", key=f"star_{x['code']}", help="관심종목에서 빼기" if have else "관심종목에 넣기")
    if hit:
        try:
            watch_save([y for y in items if y["code"] != x["code"]] if have else items + [{"code": x["code"], "name": x["name"], "sec": watch_sector(x["code"], x["name"]), "want": 0, "memo": ""}])
        except StoreError as e:
            st.error(str(e))
            return
        st.rerun()

WATCH_STEPS = ("⭐ 막 켜짐 + 거래량 확인: 규칙의 사는 자리", "⚠️ 막 켜졌지만 거래량 부족이나 과열: 사지 않기", "🟢 켜짐, 오르는 힘이 강함", "🟡 켜짐, 힘이 약해짐", "🟢 꺼짐, 음양이 켜지면 사는 자리", "🟡 꺼짐, 더 기다리기", "🔴 빨강, 사지 않기", "신호 확인 중")

def watch_rank(y):
    """매수 우선 순위: (단계, 120일선 아래면 뒤로, 단계 안에서의 차례). 막 켜진 것은 최근 것부터, 나머지는 오르는 힘이 큰 것부터"""
    if not y or "lamp" not in y:
        return 7, 0, 0
    low = int(y.get("ma") is False)
    if y["one"] and y["one_days"] <= 3:
        return int(bool(sign_doubt(y))), low, y["one_days"] - min(max(y["osc"], 0), 9) / 10
    return (2 if y["lamp"] == 2 else 3) if y["one"] else {2: 4, 1: 5, 0: 6}[y["lamp"]], low, -y["osc"]

@st.fragment(run_every=5)
def watch_list(us):
    me = "uwatch" if us else "watch"
    try:
        items = [x for x in watch_load() if (":" in x["code"]) == us]
    except StoreError as e:
        st.warning(str(e))
        return
    if not items:
        st.info("아직 관심종목이 없어요. 위에서 종목을 골라 넣어 보세요. 차트 화면의 ☆ 단추로도 넣을 수 있어요.")
        return
    count = {}
    for x in items:
        count[x["sec"]] = count.get(x["sec"], 0) + 1
    order = sorted(count, key=lambda g: (-count[g], WATCH_KINDS.index(g) if g in WATCH_KINDS else 99))
    pick = "전체"
    if len(order) > 1:
        pick = st.pills("섹터", ["전체", *order], default="전체", key=f"{me}_sec", format_func=lambda g: f"{g} {len(items) if g == '전체' else count.get(g, 0)}", label_visibility="collapsed") or "전체"
    codes, index = tuple(x["code"] for x in items), "US:AMS:SPY" if us else "069500"
    prices, lights = live_prices(codes, me) or {}, watch_lights((index, *codes))
    rows = []
    for x in items:
        p, y = prices.get(x["code"], (None, 0))[0], lights.get(x["code"])
        usd = ":" in x["code"]
        money = lambda v: f"${v:,.2f}" if usd else f"{v:,.0f}원"
        sign = "신호 확인 중" if y is None else "신호 자료 부족" if "lamp" not in y else f"{LAMPS[y['lamp']]} 종합 {'켜짐' if y['one'] else '꺼짐'} {y['one_days']}일째" if y and y["one_days"] else "신호 자료 부족"
        if y and y.get("one") and y["one_days"] <= 3:
            sign = f"{'⚠️' if watch_rank(y)[0] else '⭐'} 종합이 막 켜짐 ({y['one_days']}일째)" + (f", {sign_doubt(y)}" if sign_doubt(y) else f", 거래량 {y['push']:.1f}배" if y["push"] is not None else "")
        if y and y.get("ma") is not None:
            sign += " · 120일선 " + ("위" if y["ma"] else "아래")
        small = not usd and x["sec"] != "ETF" and p and 0 < (p.get("cap") or 0) < MID  # 300위 밖은 시험 성적이 나빴음
        want = x.get("want") or 0
        goal = "" if not want else f"원하는 가격 {money(want)}" + ("" if not p else " 도착 ★" if p["price"] <= want else f", {(1 - want / p['price']) * 100:.1f}% 더 내려야")
        rows.append({"code": x["code"], "name": x["name"], "sec": x["sec"], "rank": watch_rank(y), "price": p["price"] if p else 0, "pct": p["pct"] if p else 0, "none": not p, "sub": f"{x['sec']} · {sign}" if len(order) > 1 and pick == "전체" else sign, "sub2": " · ".join(t for t in ("⚠️ 작은 회사, 조심 (시가총액 300등 밖)" if small else "", goal, x.get("memo")) if t)})
    calm = (lights.get(index) or {}).get("calm")
    if calm is False:
        st.warning("지금은 시장이 120일 평균 아래라, 규칙대로면 **순위가 높아도 새로 사지 않는 때**예요.")
    rows = sorted([x for x in rows if pick in ("전체", x["sec"])], key=lambda x: x["rank"])
    for n, x in enumerate(rows):
        x["name"] = f"{n + 1}. {x['name']}"
    for group, title in enumerate(WATCH_STEPS):
        part = [x for x in rows if x["rank"][0] == group]
        if part:
            st.markdown(f"**{title} ({len(part)})**")
            result_cards(f"{me}_{group}", part, 100, rows)

@st.fragment(run_every=2)
def watch_wait(us):
    """종목 이름 목록이 준비되면 저절로 다시 그림"""
    if search_names(us):
        st.rerun()
    st.caption("종목 이름을 준비하는 중이에요. 준비되면 저절로 나와요.")

def watch_tab(us=False):
    if not GIST_TOKEN:
        st.info("종목을 앱에 저장하도록 설정하면 쓸 수 있어요.")
        return
    if not login("uwatch" if us else "watch"):
        return
    if not us:  # 처음 화면이라 내 주식에서 하던 뒷일도 여기서 시작
        keep_signs()
        if NOTE_URL:
            keep_note(NOTE_URL)
    me, no = "uwatch" if us else "watch", st.session_state.get("watch_no", 0)
    said = st.session_state.pop("watch_said", None)
    if said:
        st.toast(said)  # 화면에 자리를 차지하지 않게. 칸이 밀리면 펼친 곳이 접힘
    try:
        items = watch_load()
    except StoreError as e:
        st.warning(str(e))
        return
    mine = [x for x in items if (":" in x["code"]) == us]
    names = search_names(us)
    kinds = [*WATCH_KINDS, *dict.fromkeys(x["sec"] for x in items if x["sec"] not in WATCH_KINDS)]
    with st.expander("➕ 관심종목 추가", expanded=not mine):
        if not names:
            watch_wait(us)
        else:
            raw = pick_box(st.multiselect, "종목 (하나 고르고 이어서 또 적으면 돼요)", names, key=f"{me}_add_{no}", placeholder="이름을 적고 고르세요")
            picked = [x for x in raw if " · " in x]
            for word in dict.fromkeys(w.strip() for x in raw if " · " not in x for w in x.split(",") if w.strip()):
                found, same = near_names(us, word)
                if not found:
                    st.caption(f"'{word}'와(과) 비슷한 종목을 찾지 못했어요. 이름을 다시 확인해 주세요.")
                    continue
                picked += st.pills(f"'{word}' 찾은 종목. 여러 개 눌러도 돼요", found, default=found[:1] if same or len(found) == 1 else None, selection_mode="multi", key=f"{me}_near_{no}_{word}") or []
            picked = list(dict.fromkeys(picked))
            sec = st.selectbox("섹터", ["자동으로 고르기", *kinds], key=f"{me}_kind_{no}")
            if st.button("관심종목에 넣기", key=f"{me}_go_{no}", type="primary", disabled=not picked, use_container_width=True):
                have, new = {x["code"] for x in items}, []
                for text in picked:
                    code, name = search_code(us, text)
                    name = re.sub(r"\s*\([A-Z]+\)$", "", name) if us else name
                    if code not in have:
                        new.append({"code": code, "name": name, "sec": watch_sector(code, text.rsplit(" · ", 1)[0]) if sec == "자동으로 고르기" else sec, "want": 0, "memo": ""})
                if new:
                    watch_put(items + new, f"{len(new)}종목을 넣었어요. " + ", ".join(f"{x['name']}({x['sec']})" for x in new[:5]))
                else:
                    st.info("이미 관심종목에 있어요.")
    if mine:
        with st.expander("✏️ 섹터·가격 고치기, 빼기"):
            i = st.selectbox("종목", range(len(mine)), format_func=lambda i: f"{mine[i]['name']} ({mine[i]['sec']})", key=f"{me}_ed_{no}")
            x = mine[i]
            with st.form(f"{me}_form_{no}_{i}", border=False):
                sec = st.selectbox("섹터", kinds, index=kinds.index(x["sec"]))
                own = st.text_input("없는 섹터면 직접 적기", max_chars=15, placeholder="예: 양자컴퓨터").strip()
                want = st.text_input(f"사고 싶은 가격 ({'달러' if us else '원'})", f"{x['want']:,.{2 if us else 0}f}" if x.get("want") else "", placeholder="안 적어도 돼요")
                memo = st.text_input("메모", x.get("memo", ""), max_chars=60)
                save = st.form_submit_button("저장", type="primary", use_container_width=True)
            if save:
                num = re.sub(r"[^0-9.]", "", want)
                try:
                    num = float(num) if num else 0
                except ValueError:
                    num = None
                if num is None:
                    st.error("가격을 숫자로 적어 주세요.")
                else:
                    watch_put([{**y, "sec": own or sec, "want": num, "memo": memo.strip()} if y["code"] == x["code"] else y for y in items], f"{x['name']}: 고쳤어요")
            if st.button("관심종목에서 빼기", key=f"{me}_ex_{no}_{i}", use_container_width=True):
                watch_put([y for y in items if y["code"] != x["code"]], f"{x['name']}: 관심종목에서 뺐어요")
    watch_list(us)
    if mine:
        st.caption("순위는 종합 신호로 저절로 바뀌어요. 막 켜졌고 거래량이 충분하며 과열이 아닌 종목이 맨 위예요. 같은 칸에서는 120일선 위인 것이 먼저이고, 그다음은 오르는 힘이 큰 것부터예요. 신호는 마지막으로 장이 끝난 날 기준이고, 꼭 오른다는 뜻은 아니에요. 종목을 누르면 차트가 나와요.")

@st.fragment
def country(us):
    """한국, 미국 화면. 아래 메뉴에서 고른 것만 그림"""
    where = "us" if us else "kr"
    with keyed(f"menu_{where}"):
        key = f"menu_pick_{where}"
        def keep():  # 고른 메뉴를 다시 눌러도 꺼지지 않게
            st.session_state[key] = st.session_state[key] or st.session_state.get(key + "_was", MENU[0])
            st.session_state[key + "_was"] = st.session_state[key]
        pick = st.pills("메뉴", [m for m in MENU if m != "수급" or not us], default=MENU[0], key=key, label_visibility="collapsed", on_change=keep)
    search_box(us)
    if pick == "관심종목":
        watch_tab(us)
    elif pick == "실시간 조회":
        hot_tab(us)
    elif pick == "수급":
        flow_tab()
    elif pick == "BB3+MACD":
        bb3_tab(us)
    elif pick == "음양":
        yang_tab(us)
    elif pick == "신음양":
        eum_tab(us)
    elif pick == "급등":
        gain_tab(us)
    elif pick == "거래대금":
        amount_tab(us)
    else:
        (us_tab if us else my_stocks_tab)()

# ═══════════════════════════════════════════════════════════
#   메인 UI - TAB
# ═══════════════════════════════════════════════════════════
if not APP_KEY or not APP_SECRET:
    st.error("⚠️ API 키가 설정되지 않았습니다!")
    st.info("Streamlit Cloud Secrets에 APP_KEY, APP_SECRET을 입력하세요.")
else:
    holder, solo = st.empty(), st.session_state.get("solo")
    if solo:
        with holder.container():
            solo_view()
    else:
        holder.empty()
    with keyed("home_link"):
        st.link_button("‹ 뒤로", HOME_URL)
    with keyed("shot_box"):
        if GIST_TOKEN and st.session_state.get("my_ok") == login_box()["round"]:
            shot_button()
    kr, us = st.tabs(["한국", "미국"])
    with kr:
        country(False)
    with us:
        country(True)
    desk = st.session_state.pop("desk", None)
    if desk and not solo and st.session_state.get("my_ok") == login_box()["round"]:
        desk_dialog(desk)

st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #94a3b8; font-size: 11px;'>
💚 KIS Dashboard Complete | 모바일 무료 버전<br>
BB3 + MACD + 15% 급등 + 거래대금 통합 분석
</div>
""", unsafe_allow_html=True)
