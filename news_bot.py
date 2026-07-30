import urllib.parse
import xml.etree.ElementTree as ET
import urllib.request
import requests

DISCORD_WEBHOOK_URL = "https://discord.com/api/webhooks/1532217961342046258/j6ZNhMtdHPEZ65imRKbF_AoEtJQ5_jrg-p4fA5UPNo2-_ZXc4Thhancl3br9--J145Bf"
KEYWORDS = ["풍력", "디케이티"]

def send_discord_msg(content):
    payload = {"content": content}
    try:
        response = requests.post(DISCORD_WEBHOOK_URL, json=payload)
        response.raise_for_status()
    except Exception as e:
        print(f"디스코드 전송 실패: {e}")

def check_news():
    print("📰 최신 뉴스 검색 중...")
    new_articles = []

    for keyword in KEYWORDS:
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

    if new_articles:
        message = "🚨 **[최신 뉴스 알림]**\n\n" + "\n\n".join(new_articles)
        send_discord_msg(message)
        print(f"✅ {len(new_articles)}건의 새 뉴스 알림 전송 완료!")
    else:
        print("ℹ️ 최근 1시간 내 새로운 뉴스가 없습니다.")

if __name__ == "__main__":
    check_news()
