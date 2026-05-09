import urllib.request, urllib.parse, json

# Login as 张三 (regular user - has data)
params = urllib.parse.urlencode({'username': '张三', 'password': '123456'}).encode()
req = urllib.request.Request('http://localhost:8080/api/auth/login', data=params, headers={'Content-Type': 'application/x-www-form-urlencoded'})
resp = urllib.request.urlopen(req)
token = json.loads(resp.read())['access_token']
headers_auth = {'Authorization': f'Bearer {token}'}

def api_get(path):
    r = urllib.request.Request(f'http://localhost:8080{path}', headers=headers_auth)
    resp = urllib.request.urlopen(r)
    return json.loads(resp.read())

print("=== Dashboard ===")
d = api_get('/api/statistics/dashboard')
print(f"  total_detections: {d['total_detections']}")
print(f"  today_detections: {d['today_detections']}")
print(f"  recent_records: {len(d['recent_records'])}条")
print(f"  gallery_images: {len(d['gallery_images'])}张")
print(f"  trend_data: {len(d['trend_data'])}天")

print("=== Alerts ===")
a = api_get('/api/alerts/list')
print(f"  预警数量: {len(a['items'])}")

print("=== Pesticides ===")
p = api_get('/api/pesticides/list')
print(f"  农药数量: {len(p)}")

print("=== Favorites ===")
f = api_get('/api/favorites/list')
print(f"  收藏数量: {len(f['items'])}")
if f['items']:
    print(f"  第一条: {f['items'][0]}")

print("=== Notifications ===")
n = api_get('/api/notifications/list')
print(f"  通知数量: {len(n['items'])}")

print("=== History ===")
h = api_get('/api/records')
print(f"  历史记录: {h['total']}条")

print("=== Diseases ===")
dis = api_get('/api/diseases')
print(f"  病害知识库: {dis['total']}条")

print("=== Analysis ===")
an = api_get('/api/statistics/analysis')
print(f"  crop_stats: {len(an['crop_stats'])}")
print(f"  severity_stats: {len(an['severity_stats'])}")
print(f"  top_diseases: {len(an['top_diseases'])}")
print(f"  monthly_stats: {len(an['monthly_stats'])}")

print("=== Feedback ===")
fb = api_get('/api/feedbacks')
print(f"  反馈数量: {fb['total']}条")

print("=== Yields ===")
y = api_get('/api/yields/list')
print(f"  产量记录: {y['total']}条")

print("=== Calendar ===")
cal = api_get('/api/calendar/list')
print(f"  日历事件: {len(cal['items'])}条")

print("=== Fields ===")
fi = api_get('/api/fields/list')
print(f"  地块信息: {len(fi['items'])}条")

print("=== Logs ===")
lg = api_get('/api/logs/list')
print(f"  操作日志: {lg['total']}条")

print("\n=== ALL TESTS PASSED ===")
