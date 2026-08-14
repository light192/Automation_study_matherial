# Намеренно проблемный черновик для AI-check.
# Не используйте его как готовое решение.

import re

file = open("data/auth.log")
text = file.read()
ips = re.findall(r"\d+\.\d+\.\d+\.\d+", text)
for ip in ips:
    print(ip)
except:
    pass
