 import os
  import requests
  import feedparser
  from datetime import datetime

  today = datetime.now().strftime('%d.%m.%Y')
  api_key = os.environ['RESEND_API_KEY']

  feed = feedparser.parse('https://news.sap.com/feed/')
  items = feed.entries[:7]

  news_html = ''
  for item in items:
      title = item.get('title', '')
      summary = item.get('summary', '')[:300].strip()
      link = item.get('link', '')
      news_html += f'''
      <li style="margin-bottom:20px;">
          <strong>{title}</strong><br/>
          {summary}...<br/>
          <a href="{link}" style="color:#0070b8;">Weiterlesen</a>
      </li>'''

  html = f"""
  <html><body style="font-family:Arial,sans-serif;max-width:700px;margin:0 auto;padding:20px;">
    <h1 style="color:#0070b8;">SAP News &ndash; {today}</h1>
    <p>Die wichtigsten SAP-Neuigkeiten von heute:</p>
    <ul>{news_html}</ul>
    <p style="color:#999;font-size:12px;">Automatisch erstellt von deinem SAP News Agenten.</p>
  </body></html>
  """

  response = requests.post(
      'https://api.resend.com/emails',
      headers={'Authorization': f'Bearer {api_key}'},
      json={
          'from': 'SAP News Agent <onboarding@resend.dev>',
          'to': ['christian.blaeser95@gmail.com'],
          'subject': f'SAP News - {today}',
          'html': html
      }
  )

  print('Status:', response.status_code)
  print('Response:', response.text)
