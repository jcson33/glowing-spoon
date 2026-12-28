import altair as alt
import streamlit as st
import requests
import pandas as pd
import numpy as np
import datetime
import time
import hmac
import html
import io
import threading
import zipfile
from zoneinfo import ZoneInfo
from datetime import datetime as dt

st.set_page_config(
    page_title="KIS Dashboard Complete",
    page_icon="📊",
    layout="wide"
)

# 폰에서 종목이 첫 화면에 보이도록 위쪽을 줄임
st.markdown("""<style>
[data-testid="stMainBlockContainer"],.block-container{padding:3.4rem 1rem 5rem;max-width:900px}
[data-testid="stElementToolbar"]:has(+ * .vega-embed),[class*="st-key-chart_"] [data-testid="stElementToolbar"]{display:none}
[class*="st-key-chart_"]{gap:.2rem}
[class*="st-key-card_"]{scroll-margin-top:70px;position:relative;border-top:1px solid #94a3b855}
[class*="st-key-card_"] [data-testid="stElementContainer"]:has(.stButton),[class*="st-key-card_"] .stElementContainer:has(.stButton){position:absolute!important;inset:0;z-index:2;width:100%!important;height:100%}
[class*="st-key-card_"] .stButton,[class*="st-key-card_"] .stButton>*{height:100%;width:100%}
[class*="st-key-card_"] .stButton button{height:100%;width:100%;opacity:0;cursor:pointer}
[class*="st-key-card_"]:has(button:active){background:#94a3b822}
[class*="st-key-card_"]:has(button:focus-visible){outline:2px solid #2f7bf6;border-radius:8px}
</style>""", unsafe_allow_html=True)

APP_KEY = st.secrets.get("APP_KEY", "")
APP_SECRET = st.secrets.get("APP_SECRET", "")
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
@st.cache_resource
def get_kis_client():
    return KISClient({"APP_KEY": APP_KEY, "APP_SECRET": APP_SECRET, "BASE_URL": BASE_URL})

class KISClient:
    def __init__(self, cfg):
        self.cfg = cfg
        self.token = None
        self.token_time = 0
        self.lock = threading.Lock()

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

    def get_top_volume_stocks(self, market="ALL", count=100):
        stocks = []
        try:
            markets = [("0001", "코스피"), ("1001", "코스닥")]
            seen = set()
            
            for mcode, mname in markets:
                if len(stocks) >= count:
                    break
                url = f"{self.cfg['BASE_URL']}/uapi/domestic-stock/v1/quotations/volume-rank"
                headers = {
                    "content-type": "application/json; charset=utf-8",
                    "authorization": f"Bearer {self.token}",
                    "appkey": self.cfg["APP_KEY"],
                    "appsecret": self.cfg["APP_SECRET"],
                    "tr_id": "FHPST01710000",
                    "custtype": "P",
                }
                params = {
                    "FID_COND_MRKT_DIV_CODE": "J",
                    "FID_COND_SCR_DIV_CODE": "20171",
                    "FID_INPUT_ISCD": mcode,
                    "FID_DIV_CLS_CODE": "0",
                    "FID_BLNG_CLS_CODE": "3",
                    "FID_TRGT_CLS_CODE": "111111111",
                    "FID_TRGT_EXLS_CLS_CODE": "0000000000",
                }
                
                r = requests.get(url, headers=headers, params=params, timeout=10)
                if r.status_code == 200:
                    data = r.json()
                    for row in data.get("output", []):
                        code = row.get("mksc_shrn_iscd")
                        name = row.get("hts_kor_isnm")
                        if code and name and code not in seen:
                            seen.add(code)
                            stocks.append((code, name))
                time.sleep(0.3)
        except:
            pass
        
        return stocks[:count]

    def get_price(self, code):
        """현재가 한 종목. 통합 시세(UN)를 먼저 보고, 안 되면 한국거래소(J) 시세"""
        url = f"{self.cfg['BASE_URL']}/uapi/domestic-stock/v1/quotations/inquire-price"
        headers = {
            "content-type": "application/json; charset=utf-8",
            "authorization": f"Bearer {self.token}",
            "appkey": self.cfg["APP_KEY"],
            "appsecret": self.cfg["APP_SECRET"],
            "tr_id": "FHKST01010100",
            "custtype": "P",
        }
        for market in ("UN", "J"):
            try:
                r = requests.get(url, headers=headers, timeout=5, params={
                    "FID_COND_MRKT_DIV_CODE": market, "FID_INPUT_ISCD": code})
                data = r.json()
                if data.get("msg_cd") in ("EGW00121", "EGW00123"):  # 토큰 만료
                    self.token = None
                    return None
                out = data.get("output") or {}
                price = float(out.get("stck_prpr") or 0)
                if data.get("rt_cd") == "0" and price > 0:
                    return {"price": price, "diff": float(out.get("prdy_vrss") or 0),
                            "pct": float(out.get("prdy_ctrt") or 0)}
            except (requests.RequestException, ValueError):
                pass
            time.sleep(0.06)
        return None

    def get_daily_chart(self, ticker, days=95):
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
            end = datetime.datetime.now().strftime("%Y%m%d")
            start = (datetime.datetime.now() - datetime.timedelta(days=140)).strftime("%Y%m%d")
            params = {
                "FID_COND_MRKT_DIV_CODE": "J",
                "FID_INPUT_ISCD": ticker,
                "FID_INPUT_DATE_1": start,
                "FID_INPUT_DATE_2": end,
                "FID_PERIOD_DIV_CODE": "D",
                "FID_ORG_ADJ_PRC": "0",
            }
            
            r = requests.get(url, headers=headers, params=params, timeout=10)
            if r.status_code == 200:
                data = r.json()
                if data.get("rt_cd") == "0":
                    rows = data.get("output2", [])
                    parsed = []
                    for row in rows:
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
                    parsed = [p for p in parsed if p["close"] > 0]
                    parsed.sort(key=lambda x: x["date"])
                    return parsed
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
    }

def analyze_gainers(client, stocks, threshold=15.0):
    gainers = []
    progress_bar = st.progress(0)
    status_text = st.empty()
    
    for idx, (code, name) in enumerate(stocks):
        status_text.text(f"분석 중... {idx+1}/{len(stocks)}")
        progress_bar.progress((idx + 1) / len(stocks))
        
        chart = client.get_daily_chart(code)
        daily = calc_daily_gain(chart)
        
        if daily and daily["gain_pct"] >= threshold:
            avg_price = (daily["high"] + daily["low"]) / 2
            trade_amount = avg_price * daily["vol"] / 100_000_000
            high_low_range = (daily["high"] - daily["low"]) / daily["low"] * 100 if daily["low"] > 0 else 0
            
            gainers.append({
                "종목명": name,
                "코드": code,
                "상승률(%)": round(daily["gain_pct"], 2),
                "현재가": int(daily["close"]),
                "거래대금(억)": round(trade_amount, 1),
                "고저폭(%)": round(high_low_range, 2),
            })
        
        time.sleep(0.1)
    
    progress_bar.empty()
    status_text.empty()
    
    return pd.DataFrame(gainers).sort_values("상승률(%)", ascending=False)

def analyze_bb3_macd(client, stocks):
    results = []
    progress_bar = st.progress(0)
    status_text = st.empty()
    
    for idx, (code, name) in enumerate(stocks):
        status_text.text(f"분석 중... {idx+1}/{len(stocks)}")
        progress_bar.progress((idx + 1) / len(stocks))
        
        chart = client.get_daily_chart(code)
        result = check_bb3_macd(chart)
        
        if result and (result["bb3_touch"] or "골든" in result["macd_state"]):
            results.append({
                "종목명": name,
                "코드": code,
                "현재가": int(result["close"]),
                "BB3": "✅ 터치" if result["bb3_touch"] else "대기",
                "MACD": result["macd_state"],
            })
        
        time.sleep(0.1)
    
    progress_bar.empty()
    status_text.empty()
    
    return pd.DataFrame(results)

# ═══════════════════════════════════════════════════════════
#   내 종목 실시간
# ═══════════════════════════════════════════════════════════
KST = ZoneInfo("Asia/Seoul")
MY_PASSWORD = str(st.secrets.get("MY_PASSWORD", ""))
MY_STOCKS = str(st.secrets.get("MY_STOCKS", ""))
HOME_URL = str(st.secrets.get("HOME_URL", "https://claude.ai/artifact/2B7nz4jjvsqkaFUMBbpdyh#home"))

@st.cache_data(ttl=86400, show_spinner="종목코드를 찾는 중...")
def load_codes():
    """한국투자증권이 공개하는 종목코드 파일로 종목명 -> 코드 표를 만듦"""
    codes = {}
    for market, tail in (("kospi", 228), ("kosdaq", 222)):
        r = requests.get(f"https://new.real.download.dws.co.kr/common/master/{market}_code.mst.zip", timeout=20)
        r.raise_for_status()
        with zipfile.ZipFile(io.BytesIO(r.content)) as z:
            text = z.read(z.namelist()[0]).decode("cp949", errors="ignore")
        for line in text.splitlines():
            head = line[:-tail]
            if len(head) > 21:
                codes[head[21:].replace(" ", "").upper()] = head[:9].strip()
    return codes

def parse_stocks(text):
    """한 줄에 한 종목: 종목명, 코드(비워도 됨), 수량, 평균매수가, 계좌"""
    rows, bad = [], []
    for line in text.splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        part = [x.strip() for x in line.split(",")]
        try:
            name, code, qty, avg = part[0], part[1], float(part[2]), float(part[3])
            if not name or qty <= 0 or avg <= 0:
                raise ValueError
            rows.append({"name": name, "code": code, "qty": qty, "avg": avg,
                         "acc": part[4] if len(part) > 4 else ""})
        except (IndexError, ValueError):
            bad.append(line)
    if any(not r["code"] for r in rows):
        try:
            codes = load_codes()
        except Exception:
            codes = {}
        for r in rows:
            r["code"] = r["code"] or codes.get(r["name"].replace(" ", "").upper(), "")
    return rows, bad

@st.cache_data(ttl=4, show_spinner=False)
def live_prices(codes):
    """여러 화면을 열어도 4초에 한 번만 조회"""
    client = get_kis_client()
    if not client.authenticate():
        return None
    out = {}
    for code in codes:
        out[code] = client.get_price(code)
        time.sleep(0.06)
    return out

def market_open():
    now = dt.now(KST)
    return now.weekday() < 5 and datetime.time(8, 0) <= now.time() <= datetime.time(20, 0)

def color(v):  # 오르면 빨강, 내리면 파랑
    return "#e5383b" if v > 0 else "#2f7bf6" if v < 0 else "#94a3b8"

def box(label, value, sub="", v=0):
    return (f"<div style='flex:1 1 0;min-width:0;border:1px solid #94a3b855;border-radius:12px;padding:8px 6px;text-align:center'>"
            f"<div style='font-size:13px;opacity:.75'>{label}</div>"
            f"<div style='font-size:clamp(14px,4vw,22px);font-weight:700;white-space:nowrap;color:{color(v) if v else 'inherit'}'>{value}</div>"
            f"<div style='font-size:13px;color:{color(v)}'>{sub}</div></div>")

@st.cache_data(ttl=60, show_spinner="차트를 불러오는 중...")
def chart_data(code):
    """일봉과 지표. 1분에 한 번만 다시 받음"""
    client = get_kis_client()
    rows = client.get_daily_chart(code) if client.authenticate() else None
    if not rows or len(rows) < 30:
        return None, None
    df = pd.DataFrame(rows)
    close = df["close"].to_numpy()
    df["open"] = df["open"].where(df["open"] > 0, df["close"])
    df["mid"], df["upper"], df["lower"] = calc_bollinger(close, 20, 3)
    df["ma5"] = df["close"].rolling(5).mean()
    df["macd"], df["signal"], df["hist"] = calc_macd(close)
    df["day"] = df["date"].str[4:6] + "/" + df["date"].str[6:8]
    df["up"] = df["close"] >= df["open"]
    return df.tail(60).reset_index(drop=True), check_bb3_macd(rows)

def draw_chart(row):
    df, sig = chart_data(row["code"])
    if df is None:
        st.info("차트를 불러오지 못했어요. 잠시 뒤 종목을 다시 눌러 주세요.")
        return
    red, blue = "#e5383b", "#2f7bf6"
    n = len(df)
    ticks = [d for i, d in enumerate(df["date"]) if (n - 1 - i) % 12 == 0]
    def x(labels):
        return alt.X("date:O", axis=alt.Axis(values=ticks, labels=labels, ticks=labels, title=None, labelAngle=0,
                     labelExpr="slice(datum.value,4,6)+'/'+slice(datum.value,6,8)", grid=False))
    def y(field, fmt=",.0f", zero=False, count=5):
        return alt.Y(field, title=None, scale=alt.Scale(zero=zero),
                     axis=alt.Axis(format=fmt, tickCount=count, minExtent=54, maxExtent=54, gridOpacity=.25))
    candle = alt.condition("datum.up", alt.value(red), alt.value(blue))
    tip = [alt.Tooltip("day:N", title="날짜")] + [alt.Tooltip(f"{k}:Q", title=t, format=",.0f") for k, t in
           (("open", "시가"), ("high", "고가"), ("low", "저가"), ("close", "종가"), ("lower", "BB3 하단"))]
    base = alt.Chart(df)
    def line(field, c, w=1.4, dash=None):
        return base.mark_line(color=c, strokeWidth=w, strokeDash=dash or [1, 0]).encode(x=x(True), y=y(f"{field}:Q"))
    layers = [line("upper", "#94a3b8", 1.2, [4, 3]), line("mid", "#94a3b8", 1), line("lower", "#1fa971", 2),
              line("ma5", "#f59e0b", 1.6),
              base.mark_rule(strokeWidth=1.2).encode(x=x(True), y=y("low:Q"), y2="high:Q", color=candle, tooltip=tip),
              base.mark_bar(size=4).encode(x=x(True), y=y("open:Q"), y2="close:Q", color=candle, tooltip=tip)]
    low, high = np.nanmin(df[["low", "lower"]].to_numpy()), np.nanmax(df[["high", "upper"]].to_numpy())
    near = low <= row["avg"] <= high
    if near:  # 내 평균 매수가가 화면 안에 있을 때만 표시
        layers.append(alt.Chart(pd.DataFrame({"v": [row["avg"]]})).mark_rule(color="#a855f7", strokeDash=[6, 4], strokeWidth=1.8).encode(y="v:Q"))
    name = html.escape(row["name"])
    st.markdown(f"<div style='font-size:14px;margin-top:4px;padding-bottom:18px'><b>{name}</b> 일봉 60일"
                f" <span style='color:#1fa971'>━ BB3 하단</span> <span style='color:#f59e0b'>━ 5일선</span>"
                f" <span style='color:#94a3b8'>━ 20일선</span>" + (" <span style='color:#a855f7'>┅ 내 평균</span>" if near else "") + "</div>",
                unsafe_allow_html=True)
    k = row["code"]
    st.altair_chart(alt.layer(*layers).properties(height=270, width="container"), key=f"p_{k}")
    st.altair_chart(base.mark_bar(size=4).encode(x=x(False), y=alt.Y("vol:Q", title=None, axis=alt.Axis(tickCount=2, minExtent=54, maxExtent=54, gridOpacity=.25, labelExpr="datum.value ? format(datum.value/10000, ',.0f')+'만' : '0'")), color=candle,
                    tooltip=[alt.Tooltip("day:N", title="날짜"), alt.Tooltip("vol:Q", title="거래량", format=",.0f")]).properties(height=70, width="container"), key=f"v_{k}")
    macd_y = lambda f: y(f, ",.0f", True, 3)
    st.altair_chart(alt.layer(
        base.mark_bar(size=4, opacity=.5).encode(x=x(True), y=macd_y("hist:Q"), color=alt.condition("datum.hist >= 0", alt.value(red), alt.value(blue))),
        base.mark_line(color="#f59e0b", strokeWidth=1.6).encode(x=x(True), y=macd_y("macd:Q")),
        base.mark_line(color="#94a3b8", strokeWidth=1.4).encode(x=x(True), y=macd_y("signal:Q"))).properties(height=110, width="container"), key=f"m_{k}")
    last = df.iloc[-1]
    st.caption(f"BB3 하단 {last['lower']:,.0f}원 ({'최근 5일 안에 닿음' if sig['bb3_touch'] else '닿지 않음'}), "
               f"5일선 {last['ma5']:,.0f}원 ({'위' if last['close'] >= last['ma5'] else '아래'}), MACD {sig['macd_state']}. "
               "위부터 가격, 거래량, MACD(주황)와 시그널(회색)이에요. 1분마다 바뀌어요.")

def pick_chart(i):
    st.session_state["my_chart"] = None if st.session_state.get("my_chart") == i else i

@st.fragment(run_every=5 if market_open() else 60)
def show_live():
    rows, bad = parse_stocks(MY_STOCKS)
    if bad:
        st.warning("읽지 못한 줄이 있어요: " + " / ".join(bad))
    if not rows:
        st.info("Secrets의 MY_STOCKS에 종목을 넣어 주세요. 자산노트의 '실시간용 복사' 버튼을 쓰면 편해요.")
        return
    prices = live_prices(tuple(sorted({r["code"] for r in rows if r["code"]})))
    if prices is None:
        st.error("한국투자증권 인증에 실패했어요. 1분 뒤 저절로 다시 시도해요. 계속되면 APP_KEY와 APP_SECRET을 확인해 주세요.")
        time.sleep(1)
        return
    for r in rows:
        r["p"] = prices.get(r["code"])
    ok = [r for r in rows if r["p"]]
    cost = sum(r["qty"] * r["avg"] for r in ok)
    value = sum(r["qty"] * r["p"]["price"] for r in ok)
    today = sum(r["qty"] * r["p"]["diff"] for r in ok)
    profit = value - cost
    if ok:
        prev = value - today
        st.markdown("<div style='display:flex;gap:6px'>"
                    + box("평가금액", f"{value:,.0f}원", f"<span style='color:#94a3b8'>{len(ok)}종목</span>")
                    + box("평가손익", f"{profit:+,.0f}원", f"{profit / cost * 100:+.2f}%", profit)
                    + box("오늘 변동", f"{today:+,.0f}원", f"{today / prev * 100:+.2f}%" if prev else "", today)
                    + "</div>", unsafe_allow_html=True)
    for i, r in enumerate(rows):
        r["i"] = i
    for r in sorted(rows, key=lambda r: -(r["qty"] * r["p"]["price"] if r["p"] else 0)):
        name = html.escape(r["name"])
        info = f"{r['qty']:,.0f}주, 평균 {r['avg']:,.0f}원" + (f", {html.escape(r['acc'])}" if r["acc"] else "")
        if r["p"]:
            p, g = r["p"], (r["p"]["price"] - r["avg"]) * r["qty"]
            right = (f"<div style='font-size:20px;font-weight:700'>{p['price']:,.0f}원 "
                     f"<span style='font-size:14px;color:{color(p['pct'])}'>{p['pct']:+.2f}%</span></div>"
                     f"<div style='font-size:15px;font-weight:600;color:{color(g)}'>{g:+,.0f}원 ({(p['price'] / r['avg'] - 1) * 100:+.1f}%)</div>")
        else:
            right = "<div style='color:#94a3b8'>" + ("시세를 못 받았어요" if r["code"] else "종목코드를 적어 주세요") + "</div>"
        opened = st.session_state.get("my_chart") == r["i"]
        card = (f"<div style='display:flex;flex-wrap:wrap;justify-content:space-between;gap:4px 8px;padding:10px 2px'>"
                  f"<div><div style='font-size:17px;font-weight:700'>{name} <span style='font-size:13px;opacity:.6'>{'▲ 닫기' if opened else '📈 차트'}</span></div><div style='font-size:13px;opacity:.7'>{info}</div></div>"
                  f"<div style='text-align:right;margin-left:auto'>{right}</div></div>")
        try:
            place = st.container(key=f"card_{r['i']}")
        except TypeError:  # 옛날 Streamlit
            place = st.container()
        with place:
            st.markdown(card, unsafe_allow_html=True)
            st.button(f"{r['name']} 차트", key=f"pick_{r['i']}", on_click=pick_chart, args=(r["i"],))
        if opened and r["code"]:
            try:
                area = st.container(key=f"chart_{r['i']}")
            except TypeError:
                area = st.container()
            with area:
                draw_chart(r)
    miss = len(rows) - len(ok)
    st.caption(f"투자한 돈 {cost:,.0f}원. {dt.now(KST):%m월 %d일 %H:%M:%S} 기준, " + ("5초마다 새로 고침" if market_open() else "장이 닫혀 1분마다 새로 고침")
               + (f", 시세가 없는 {miss}종목은 합계에서 뺐어요" if miss else "") + ". 수수료와 세금은 빼지 않은 금액이에요.")

@st.cache_resource
def fail_box():
    return {"n": 0, "until": 0.0}

def my_stocks_tab():
    st.link_button("← 자산노트로 돌아가기", HOME_URL)
    if len(MY_PASSWORD) < 6:
        st.warning("먼저 비밀번호를 정해 주세요. 이 주소를 아는 사람이 내 종목을 볼 수 없게 막아 줘요.")
        st.code('MY_PASSWORD = "6자 이상으로 직접 정한 비밀번호"\nMY_STOCKS = """\n종목명, 코드, 수량, 평균매수가, 계좌\n"""', language="toml")
        return
    if not st.session_state.get("my_ok"):
        with st.form("my_login"):
            pw = st.text_input("비밀번호", type="password")
            go = st.form_submit_button("열기")
        if not go:
            return
        fail = fail_box()
        if time.time() < fail["until"]:
            st.error("여러 번 틀려서 잠시 잠갔어요. 1분 뒤에 다시 해 주세요.")
            return
        if not hmac.compare_digest(pw.encode(), MY_PASSWORD.encode()):
            fail["n"] += 1
            if fail["n"] % 5 == 0:
                fail["until"] = time.time() + 60
            st.error("비밀번호가 달라요.")
            return
        fail["n"] = 0
        st.session_state["my_ok"] = True
        st.rerun()
    show_live()

# ═══════════════════════════════════════════════════════════
#   메인 UI - TAB
# ═══════════════════════════════════════════════════════════
if not APP_KEY or not APP_SECRET:
    st.error("⚠️ API 키가 설정되지 않았습니다!")
    st.info("Streamlit Cloud Secrets에 APP_KEY, APP_SECRET을 입력하세요.")
else:
    tab0, tab1, tab2, tab3 = st.tabs(["💼 내 종목", "🚀 15% 급등", "📈 BB3+MACD", "💰 거래대금"])
    
    st.sidebar.title("⚙️ 설정")
    top_n = st.sidebar.slider("조사 종목 수", 50, 200, 100)
    
    with tab0:
        my_stocks_tab()

    with tab1:
        st.header("🚀 15% 이상 급등 종목")
        threshold = st.slider("상승률 기준 (%)", 10, 30, 15, key="tab1_slider")
        
        if st.button("📊 스캔 시작", key="tab1_scan"):
            try:
                client = get_kis_client()
                if not client.authenticate():
                    st.error("❌ 인증 실패")
                else:
                    st.success("✅ 인증 완료")
                    stocks = client.get_top_volume_stocks("ALL", top_n)
                    df = analyze_gainers(client, stocks, threshold)
                    
                    if len(df) > 0:
                        col1, col2, col3 = st.columns(3)
                        with col1:
                            st.metric("🚀 종목 수", len(df))
                        with col2:
                            st.metric("⬆️ 최고", f"{df['상승률(%)'].max()}%")
                        with col3:
                            st.metric("💰 평균", f"{df['거래대금(억)'].mean():.0f}억")
                        
                        st.dataframe(df, use_container_width=True)
                        
                        csv = df.to_csv(index=False, encoding='utf-8-sig')
                        st.download_button(
                            label="📥 CSV 다운로드",
                            data=csv,
                            file_name=f"급등_{dt.now().strftime('%Y%m%d')}.csv",
                            mime="text/csv",
                            key="tab1_download"
                        )
                    else:
                        st.warning(f"{threshold}% 이상 급등 종목 없음")
            except Exception as e:
                st.error(f"❌ {str(e)}")
    
    with tab2:
        st.header("📈 BB3 + MACD 스크리닝")
        st.write("볼린저밴드 3σ 하단 터치 + MACD 신호 동시 확인")
        
        if st.button("🔍 스크리닝 시작", key="tab2_scan"):
            try:
                client = get_kis_client()
                if not client.authenticate():
                    st.error("❌ 인증 실패")
                else:
                    st.success("✅ 인증 완료")
                    stocks = client.get_top_volume_stocks("ALL", top_n)
                    df = analyze_bb3_macd(client, stocks)
                    
                    if len(df) > 0:
                        col1, col2 = st.columns(2)
                        with col1:
                            st.metric("🎯 신호 종목", len(df))
                        with col2:
                            bb3_count = (df["BB3"] == "✅ 터치").sum()
                            st.metric("✅ BB3 터치", bb3_count)
                        
                        st.dataframe(df, use_container_width=True)
                        
                        csv = df.to_csv(index=False, encoding='utf-8-sig')
                        st.download_button(
                            label="📥 CSV 다운로드",
                            data=csv,
                            file_name=f"BB3MACD_{dt.now().strftime('%Y%m%d')}.csv",
                            mime="text/csv",
                            key="tab2_download"
                        )
                    else:
                        st.warning("신호 종목 없음")
            except Exception as e:
                st.error(f"❌ {str(e)}")
    
    with tab3:
        st.header("💰 거래대금 분석")
        min_trade = st.slider("거래대금 기준 (억)", 100, 1000, 500)
        
        if st.button("📊 분석 시작", key="tab3_scan"):
            st.info("준비 중...")
            st.write("거래대금 500억+ 종목을 보여줍니다.")

st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #94a3b8; font-size: 11px;'>
💚 KIS Dashboard Complete | 모바일 무료 버전<br>
BB3 + MACD + 15% 급등 + 거래대금 통합 분석
</div>
""", unsafe_allow_html=True)
