# Loon 规则整理

本仓库维护个人规则整理脚本，并生成供 Loon 直接订阅的合并规则。

## Proxy 合并订阅

Loon 订阅地址：

`https://raw.githubusercontent.com/Cola201118/Loon/main/rules/Proxy.list`

GitHub Actions 每 6 小时执行一次：
1. 临时拉取 B7 的 Loon 规则源；
2. 合并 Proxy、Proxy_Domain、GitHub、Google、Telegram、Instagram、Twitter、Steam；
3. 将 Proxy_Domain 转换为 Loon 的 DOMAIN / DOMAIN-SUFFIX 格式；
4. 去重、排序，并排除本仓库 AI 与 Apple 规则中已有的重复项；
5. 仅将最终生成的 `rules/Proxy.list` 更新到仓库，不保存单独的 B7 上游文件。

也可在 GitHub Actions 页面手动运行 **Sync merged Proxy rules**。订阅内容随上游更新，具体以最近一次成功运行及提交为准。

## B7 上游

规则源来自 [blackmatrix7 / ios_rule_script](https://github.com/blackmatrix7/ios_rule_script)。本仓库脚本仅在 Actions 运行环境中临时获取源文件。

## 本地生成

在仓库目录执行：

```bash
python3 scripts/merge_proxy_rules.py > rules/Proxy.list
```

## 感谢

感谢以下项目作者及维护者的规则整理与持续维护：

- [Kianuni / AppleFlow](https://github.com/Kianuni/AppleFlow)
- [o-ocn / loon-rules](https://github.com/o-ocn/loon-rules)
- [blackmatrix7 / ios_rule_script](https://github.com/blackmatrix7/ios_rule_script)
- [poohyeban / loon-rules](https://github.com/poohyeban/loon-rules)
- [VPSDance / ai-proxy-rules](https://github.com/VPSDance/ai-proxy-rules)
- [YUDIDIFEI / Scripts](https://github.com/YUDIDIFEI/Scripts)
