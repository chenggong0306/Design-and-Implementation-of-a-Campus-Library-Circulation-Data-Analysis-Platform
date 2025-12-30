# MySQL初始化脚本
CREATE DATABASE IF NOT EXISTS jd_products CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

USE jd_products;

-- 商品表
CREATE TABLE IF NOT EXISTS products (
    id INT AUTO_INCREMENT PRIMARY KEY,
    product_id VARCHAR(50) UNIQUE NOT NULL COMMENT '商品ID',
    title VARCHAR(500) NOT NULL COMMENT '商品标题',
    price DECIMAL(10,2) DEFAULT 0 COMMENT '价格',
    original_price DECIMAL(10,2) DEFAULT NULL COMMENT '原价',
    shop_name VARCHAR(200) DEFAULT '' COMMENT '店铺名称',
    category VARCHAR(100) DEFAULT '' COMMENT '分类',
    brand VARCHAR(100) DEFAULT '' COMMENT '品牌',
    comment_count INT DEFAULT 0 COMMENT '评论数',
    good_rate DECIMAL(5,2) DEFAULT NULL COMMENT '好评率',
    image_url VARCHAR(500) DEFAULT '' COMMENT '图片URL',
    product_url VARCHAR(500) DEFAULT '' COMMENT '商品链接',
    is_self_operated BOOLEAN DEFAULT FALSE COMMENT '是否自营',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间',
    INDEX idx_category (category),
    INDEX idx_price (price),
    INDEX idx_shop (shop_name),
    INDEX idx_created (created_at)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- 用户行为表
CREATE TABLE IF NOT EXISTS user_behaviors (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id VARCHAR(50) NOT NULL COMMENT '用户ID',
    product_id VARCHAR(50) NOT NULL COMMENT '商品ID',
    behavior_type ENUM('view', 'cart', 'purchase', 'like') NOT NULL COMMENT '行为类型',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP COMMENT '行为时间',
    INDEX idx_user (user_id),
    INDEX idx_product (product_id),
    INDEX idx_type (behavior_type),
    INDEX idx_time (created_at)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

