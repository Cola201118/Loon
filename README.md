# Loon 规则整理

本仓库用于个人规则整理、去重和维护脚本。第三方规则由原作者维护，本仓库不再镜像或托管 B7（blackmatrix7）的规则文件。

## B7 上游规则

以下链接直接指向 B7 的原始 Loon 规则。规则内容、更新与可用性均以上游仓库为准：

| 规则 | B7 原始链接 |
|---|---|
| Proxy | https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/master/rule/Loon/Proxy/Proxy.list |
| Proxy_Domain | https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/master/rule/Loon/Proxy/Proxy_Domain.list |
| GitHub | https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/master/rule/Loon/GitHub/GitHub.list |
| Google | https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/master/rule/Loon/Google/Google.list |
| Telegram | https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/master/rule/Loon/Telegram/Telegram.list |
| Instagram | https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/master/rule/Loon/Instagram/Instagram.list |
| Twitter | https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/master/rule/Loon/Twitter/Twitter.list |
| Steam | https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/master/rule/Loon/Steam/Steam.list |

上游项目：[blackmatrix7 / ios_rule_script](https://github.com/blackmatrix7/ios_rule_script)

## 本地规则整理脚本

`scripts/merge_proxy_rules.py` 会从上游获取上述规则，执行格式转换、去重、排序，并排除本仓库 AI 与 Apple 规则中的重复项。

本地生成合并文件（结果只写入本地当前目录，不会自动上传）：

```bash
python3 scripts/merge_proxy_rules.py > Proxy.list
```

GitHub Actions 每 6 小时检查上游文件并在运行日志中输出统计信息，不会把上游规则下载副本或合并结果提交到本仓库。

## 感谢

感谢以下项目作者及维护者的规则整理与持续维护：

- [Kianuni / AppleFlow](https://github.com/Kianuni/AppleFlow)
- [o-ocn / loon-rules](https://github.com/o-ocn/loon-rules)
- [blackmatrix7 / ios_rule_script](https://github.com/blackmatrix7/ios_rule_script)
- [poohyeban / loon-rules](https://github.com/poohyeban/loon-rules)
- [VPSDance / ai-proxy-rules](https://github.com/VPSDance/ai-proxy-rules)
- [YUDIDIFEI / Scripts](https://github.com/YUDIDIFEI/Scripts)
