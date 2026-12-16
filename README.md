# vpngate-pool

日本 / 韩国住宅 IP 节点池，自动刷新。配合 Clash Mi 主配置使用：
主配置里的 `jp-pool` / `kr-pool` 两个 provider 拉取本仓库的
`pool-jp.yaml` / `pool-kr.yaml`。

- 数据来源：VPN Gate（筑波大学公开学术项目）公开志愿者节点
- 生成器：erick-hj010/vpngate-auto-sub 的 `build_clash.py`
- 刷新：GitHub Actions 每 3 天自动运行，也可手动点 Actions → Refresh VPNGate pools → Run workflow
- 本仓库只含公开节点数据，不含任何订阅链接、密码或个人信息

节点排序：干净档（ip-api proxy=false）按速度在前，备选档在后；
public-vpn 公共段已剔除；机房段（hosting=true）已剔除。
