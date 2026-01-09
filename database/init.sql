-- 1. 创建数据库（若已存在则忽略）
CREATE DATABASE IF NOT EXISTS ze_platform 
DEFAULT CHARACTER SET utf8mb4 
DEFAULT COLLATE utf8mb4_unicode_ci;

USE ze_platform;

-- 2. 用户系统模块表
-- 2.1 用户表（核心）
DROP TABLE IF EXISTS `user`;
CREATE TABLE `user` (
  `id` BIGINT NOT NULL AUTO_INCREMENT COMMENT '主键ID',
  `account` VARCHAR(500) NOT NULL COMMENT '账号',
	`user_name` VARCHAR(500) NOT NULL COMMENT '用户名称',
	`pass_word` VARCHAR(500) NOT NULL COMMENT '账号密码',
	
  `steam_id` VARCHAR(64) DEFAULT NULL COMMENT 'Steam唯一标识（唯一）',
  `steam_name` VARCHAR(64) DEFAULT NULL COMMENT 'Steam昵称',
  `steam_avatar` VARCHAR(255) DEFAULT NULL COMMENT 'Steam头像URL',
	
  `phone` VARCHAR(16) DEFAULT NULL COMMENT '绑定手机号（唯一）',
  `role` TINYINT NOT NULL DEFAULT 0 COMMENT '权限角色',
  `status` TINYINT NOT NULL DEFAULT 0 COMMENT '账号状态',
	
  `create_time` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '注册时间',
  `update_time` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '更新时间',
  `last_login_time` DATETIME DEFAULT NULL COMMENT '最后登录时间',
	`last_login_ip` varchar(12) DEFAULT NULL COMMENT '最后登录地址',
	
  PRIMARY KEY (`id`),
  UNIQUE KEY `uk_steam_id` (`steam_id`),
  UNIQUE KEY `uk_phone` (`phone`),
  KEY `idx_role` (`role`),
  KEY `idx_status` (`status`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='用户表';

-- 2.2 用户收藏表
DROP TABLE IF EXISTS `user_collection`;
CREATE TABLE `user_collection` (
  `id` BIGINT NOT NULL AUTO_INCREMENT COMMENT '主键ID',
  `user_id` BIGINT NOT NULL COMMENT '关联用户ID',
  `collection_type` TINYINT NOT NULL COMMENT '收藏类型：1-攻略，2-服务器，3-工具包',
  `target_id` BIGINT NOT NULL COMMENT '收藏目标ID',
  `create_time` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '收藏时间',
  PRIMARY KEY (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='用户收藏表';


-- 3. 文件存储模块表
DROP TABLE IF EXISTS `file`;
CREATE TABLE `file` (
  `id` BIGINT NOT NULL AUTO_INCREMENT COMMENT '主键ID',
  `file_name` VARCHAR(128) NOT NULL COMMENT '原始文件名',
  `file_type` TINYINT NOT NULL COMMENT '文件类型：1-攻略图片，2-用户头像，3-导航文件，4-地图包',
  `file_ext` VARCHAR(16) NOT NULL COMMENT '文件后缀（jpg/zip等）',
  `file_size` BIGINT NOT NULL COMMENT '文件大小（字节）',
  `download_url` VARCHAR(255) DEFAULT NULL COMMENT '工具包下载链接（带签名）',
  `permission` TINYINT NOT NULL DEFAULT 1 COMMENT '下载权限：0-公开，1-登录可见',
  `download_count` INT NOT NULL DEFAULT 0 COMMENT '下载次数',
  `upload_user_id` BIGINT NOT NULL COMMENT '上传人ID',
  `upload_time` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '上传时间',
  PRIMARY KEY (`id`),
  KEY `idx_file_type` (`file_type`),
  KEY `idx_upload_user_id` (`upload_user_id`),
  CONSTRAINT `fk_file_user` FOREIGN KEY (`upload_user_id`) REFERENCES `user` (`id`) ON DELETE CASCADE ON UPDATE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='文件存储表';

-- 4. 地图攻略模块表
-- 4.1 地图基础表
DROP TABLE IF EXISTS `map`;
CREATE TABLE `map` (
  `id` BIGINT NOT NULL AUTO_INCREMENT COMMENT '主键ID',
  `name` VARCHAR(64) NOT NULL COMMENT '地图中文名称',
  `english_name` VARCHAR(128) NOT NULL COMMENT '地图英文原名（唯一）',
  `difficulty` TINYINT NOT NULL COMMENT '难度：1-入门，2-进阶，3-高难',
  `type` VARCHAR(64) NOT NULL COMMENT '地图类型（线性逃脱/IP改编/BOSS战）',
  `tags` VARCHAR(128) DEFAULT NULL COMMENT '标签（多个用逗号分隔）',
  `play_time` VARCHAR(32) NOT NULL COMMENT '单局时长（如15-25分钟）',
  `status` TINYINT NOT NULL DEFAULT 0 COMMENT '状态：0-正常，1-下架',
  `create_time` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
  `update_time` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间',
  PRIMARY KEY (`id`),
  UNIQUE KEY `uk_english_name` (`english_name`),
  KEY `idx_difficulty` (`difficulty`),
  KEY `idx_type` (`type`),
  KEY `idx_status` (`status`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='地图基础表';

