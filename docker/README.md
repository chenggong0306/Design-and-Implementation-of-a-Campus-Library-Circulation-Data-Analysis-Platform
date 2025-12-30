# Docker 部署说明

## 快速启动

### 1. 环境准备
确保已安装：
- Docker 20.10+
- Docker Compose 2.0+

### 2. 配置环境变量
```bash
# 复制环境变量文件
cp .env.docker .env

# 根据需要修改 .env 中的配置
```

### 3. 启动服务
```bash
# 构建并启动所有服务
docker-compose up -d --build

# 查看服务状态
docker-compose ps

# 查看日志
docker-compose logs -f
```

### 4. 访问服务
- 前端页面: http://localhost:80
- 后端API: http://localhost:8000
- API文档: http://localhost:8000/docs

## 服务说明

| 服务 | 端口 | 说明 |
|------|------|------|
| frontend | 80 | React前端 + Nginx |
| backend | 8000 | FastAPI后端 |
| mysql | 3306 | MySQL数据库 |
| mongodb | 27017 | MongoDB数据库 |

## 常用命令

```bash
# 停止所有服务
docker-compose down

# 停止并删除数据卷（清除所有数据）
docker-compose down -v

# 重启单个服务
docker-compose restart backend

# 重新构建某个服务
docker-compose up -d --build backend

# 进入容器
docker exec -it jd-backend bash
docker exec -it jd-mysql mysql -u root -p

# 查看容器日志
docker-compose logs -f backend
docker-compose logs -f frontend
```

## 数据导入

爬虫需要在宿主机运行（因为需要Chrome浏览器）：

```bash
cd crawler

# 安装依赖
pip install -r requirements.txt

# 运行爬虫，数据会自动存入Docker中的MySQL和MongoDB
# 注意：需要修改crawler/config.py中的数据库地址为localhost
python run_crawler.py -k 手机 -p 3 --db
```

## 生产环境部署

### 修改配置
1. 修改 `.env` 中的数据库密码
2. 修改 `docker/frontend/nginx.conf` 中的 `server_name`
3. 配置HTTPS（推荐使用Nginx反向代理或云服务商的负载均衡器）

### 性能优化
1. 增加后端副本数
2. 配置MySQL主从复制
3. 添加Redis缓存层

## 故障排查

### 容器无法启动
```bash
# 查看详细日志
docker-compose logs backend

# 检查端口占用
netstat -tlnp | grep 8000
```

### 数据库连接失败
```bash
# 检查MySQL是否启动
docker-compose ps mysql

# 测试连接
docker exec -it jd-mysql mysql -u jd_user -p
```

