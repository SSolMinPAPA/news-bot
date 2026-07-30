import urllib.parse
import xml.etree.ElementTree as ET
import urllib.request
import requests

# ==========================================
# 1. 방역/축산 전용 웹훅 URL 적용 완료!
# ==========================================
DISCORD_WEBHOOK_URL = "https://discord.com/api/webhooks/1532230916632608779/MXKoVg1senUaX1WNo1RgWCmBaFeigb6H4vXuGheBhVPyRxcQ3SRo62mU2vzpFMor1_7y"

# 방역 및 축산 관련 키워드 목록
KEYWORDS = [
    "구제역",
    "가축전염병",
    "조류인플루엔자",
    "아프리카돼지열병",
    "도계장",
    "육계",
    "뉴캣슬병",
    "럼피스킨"
]

# ==========================================
# 2. 디스코드 메시지 전송 함수
# ==========================================
def send_discord_msg(content):
    payload = {"content": content}
    try:
        response = requests.post(DISCORD_WEBHOOK_URL, json=payload)
        response.raise_for_status()
    except Exception as e:
        print(f"디스코드 전송 실패: {e}")

# ==========================================
# 3. 구글 뉴스 RSS 감시 함수
# ==========================================
def check_news():
    print("📰 축산/방역 최신 뉴스 검색 중...")
    new_articles = []

    for keyword in KEYWORDS:
        # 최근 1시간 이내(when:1h) 올라온 뉴스 검색
        encoded_keyword = urllib.parse.quote(keyword)
        rss_url = f"https://news.google.com/rss/search?q={encoded_keyword}+when:1h&hl=ko&gl=KR&ceid=KR:ko"
        
        try:
            req = urllib.request.Request(rss_url, headers={'User-Agent': 'Mozilla/5.0'})
            response = urllib.request.urlopen(req)
            tree = ET.parse(response)
            root = tree.getroot()

            for item in root.findall('./channel/item'):
                title = item.find('title').text
                link = item.find('link').text
                clean_title = title.replace(" - ", " | ")
                new_articles.append(f"**[{keyword}]** {clean_title}\n🔗 <{link}>")

        except Exception as e:
            print(f"[{keyword}] 뉴스 수집 중 오류 발생: {e}")

    # 새 뉴스가 있을 때만 디스코드 알림 전송
    if new_articles:
        message = "🚨 **[축산/방역 최신 뉴스 알림]**\n\n" + "\n\n".join(new_articles)
        send_discord_msg(message)
        print(f"✅ {len(new_articles)}건의 새 뉴스 알림 전송 완료!")
    else:
        print("ℹ️ 최근 1시간 내 새로운 축산/방역 뉴스가 없습니다.")

if __name__ == "__main__":
    send_discord_msg("🔔 방역 뉴스 봇 테스트 메시지입니다! 웹훅 연결 성공!")
    check_news()
