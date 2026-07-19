import streamlit as st
import requests
import pandas as pd
import numpy as np
import datetime
import time
from datetime import datetime as dt

st.set_page_config(
    page_title="KIS Dashboard Complete",
    page_icon="📊",
    layout="wide"
)

st.title("📊 KIS Dashboard (모바일 완전판)")
st.write("💚 BB3 + MACD + 15% 급등 + 거래대금 분석 통합")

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
            if i >= period - 1:
                out[i] = arr[i - period + 1:i + 1].mean()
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

    def authenticate(self):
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
                return True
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
#   메인 UI - TAB
# ═══════════════════════════════════════════════════════════
if not APP_KEY or not APP_SECRET:
    st.error("⚠️ API 키가 설정되지 않았습니다!")
    st.info("Streamlit Cloud Secrets에 APP_KEY, APP_SECRET을 입력하세요.")
else:
    tab1, tab2, tab3 = st.tabs(["🚀 15% 급등", "📈 BB3+MACD", "💰 거래대금"])
    
    st.sidebar.title("⚙️ 설정")
    top_n = st.sidebar.slider("조사 종목 수", 50, 200, 100)
    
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
