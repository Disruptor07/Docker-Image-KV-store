# Docker-Image-KV-store

基于 Flask 的键值存储 HTTP 服务，打包成 Docker 镜像后可直接运行。

## 接口

| 方法 | 路径 | 参数 | 说明 |
| --- | --- | --- | --- |
| POST | `/set` | JSON：`key`、`value` | 写入或覆盖一个键 |
| GET | `/get` | 查询参数：`key` | 读取一个键 |
| DELETE | `/delete` | 查询参数：`key` | 删除一个键 |
| GET | `/getall` | 无 | 返回全部键值对 |

缺少 `key` 返回 400，键不存在返回 404。

## 运行

本地运行：

```bash
pip install flask
python KV.py
```

Docker 运行：

```bash
docker build -t kv-store .
docker run -p 5000:5000 kv-store
```

## 使用示例

```bash
curl -X POST http://127.0.0.1:5000/set \
  -H "Content-Type: application/json" \
  -d '{"key":"name","value":"swj"}'

curl "http://127.0.0.1:5000/get?key=name"

curl "http://127.0.0.1:5000/getall"

curl -X DELETE "http://127.0.0.1:5000/delete?key=name"
```

## 实现说明

- 数据存放在进程内的字典中，重启后丢失。
- 所有读写操作由 `threading.Lock` 保护，避免并发修改时的竞态。
- 服务监听 `0.0.0.0:5000`，方便容器外部访问。

## 已知限制

- 纯内存存储，没有持久化和容量上限。
- 没有鉴权，`debug=True` 只适合本地调试，对外部署需要关掉。
