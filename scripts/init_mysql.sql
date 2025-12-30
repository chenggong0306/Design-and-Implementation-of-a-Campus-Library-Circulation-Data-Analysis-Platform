-- 创建数据库
CREATE DATABASE IF NOT EXISTS jd_products DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

USE jd_products;

-- 商品基础信息表
CREATE TABLE IF NOT EXISTS products (
    id BIGINT PRIMARY KEY AUTO_INCREMENT,
    product_id VARCHAR(64) UNIQUE COMMENT '商品ID',
    title VARCHAR(500) COMMENT '商品标题',
    price DECIMAL(10,2) COMMENT '当前价格',
    original_price DECIMAL(10,2) COMMENT '原价',
    shop_name VARCHAR(200) COMMENT '店铺名称',
    shop_id VARCHAR(64) COMMENT '店铺ID',
    category VARCHAR(100) COMMENT '商品分类',
    brand VARCHAR(100) COMMENT '品牌',
    sales_count INT DEFAULT 0 COMMENT '销量',
    comment_count INT DEFAULT 0 COMMENT '评论数',
    good_rate DECIMAL(5,2) COMMENT '好评率',
    image_url VARCHAR(500) COMMENT '主图URL',
    product_url VARCHAR(500) COMMENT '商品链接',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间',
    INDEX idx_category (category),
    INDEX idx_brand (brand),
    INDEX idx_price (price),
    INDEX idx_shop_id (shop_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='商品基础信息表';

-- 用户表
CREATE TABLE IF NOT EXISTS users (
    id BIGINT PRIMARY KEY AUTO_INCREMENT,
    user_id VARCHAR(64) UNIQUE COMMENT '用户ID',
    username VARCHAR(100) COMMENT '用户名',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='用户表';

-- 用户行为表
CREATE TABLE IF NOT EXISTS user_behaviors (
    id BIGINT PRIMARY KEY AUTO_INCREMENT,
    user_id VARCHAR(64) COMMENT '用户ID',
    product_id VARCHAR(64) COMMENT '商品ID',
    behavior_type ENUM('view', 'click', 'cart', 'purchase', 'like') COMMENT '行为类型',
    score DECIMAL(3,1) DEFAULT 1.0 COMMENT '行为权重分数',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
    INDEX idx_user_id (user_id),
    INDEX idx_product_id (product_id),
    INDEX idx_behavior_type (behavior_type)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='用户行为表';

-- 推荐结果表
CREATE TABLE IF NOT EXISTS recommendations (
    id BIGINT PRIMARY KEY AUTO_INCREMENT,
    user_id VARCHAR(64) COMMENT '用户ID',
    product_id VARCHAR(64) COMMENT '推荐商品ID',
    score DECIMAL(10,6) COMMENT '推荐分数',
    algorithm VARCHAR(50) COMMENT '推荐算法',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    INDEX idx_user_id (user_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='推荐结果表';

