import urllib.request, urllib.parse, json, sys
sys.stdout.reconfigure(encoding='utf-8')

params = urllib.parse.urlencode({'username': 'admin', 'password': 'admin123'}).encode()
req = urllib.request.Request('http://localhost:8080/api/auth/login', data=params, headers={'Content-Type': 'application/x-www-form-urlencoded'})
resp = urllib.request.urlopen(req)
token = json.loads(resp.read())['access_token']

def api(path):
    r = urllib.request.Request('http://localhost:8080' + path, headers={'Authorization': 'Bearer ' + token})
    return json.loads(urllib.request.urlopen(r).read())

d = api('/api/statistics/dashboard')
print('Dashboard: total=%d, recent=%d, gallery=%d' % (d['total_detections'], len(d['recent_records']), len(d['gallery_images'])))

a = api('/api/alerts/list')
print('Alerts: %d' % len(a['items']))

p = api('/api/pesticides/list')
print('Pesticides: %d' % len(p))

n = api('/api/notifications/list')
print('Notifications: %d' % len(n['items']))

h = api('/api/records')
print('History: %d' % h['total'])

dis = api('/api/diseases')
print('Diseases: %d' % dis['total'])

an = api('/api/statistics/analysis')
print('Analysis: crop_stats=%d, top_diseases=%d' % (len(an['crop_stats']), len(an['top_diseases'])))

fb = api('/api/feedbacks')
print('Feedback: %d' % fb['total'])

y = api('/api/yields/list')
print('Yields: %d' % y['total'])

cal = api('/api/calendar/list')
print('Calendar: %d' % len(cal['items']))

fi = api('/api/fields/list')
print('Fields: %d' % len(fi['items']))

lg = api('/api/logs/list')
print('Logs: %d' % lg['total'])
