-- 农作物病虫害识别系统数据库初始化脚本

CREATE DATABASE IF NOT EXISTS crop_disease_db DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

USE crop_disease_db;

-- 用户表
CREATE TABLE IF NOT EXISTS `users` (
    `id` INT AUTO_INCREMENT PRIMARY KEY COMMENT '用户ID',
    `username` VARCHAR(50) NOT NULL UNIQUE COMMENT '用户名',
    `password_hash` VARCHAR(255) NOT NULL COMMENT '密码哈希',
    `phone` VARCHAR(20) DEFAULT NULL COMMENT '手机号',
    `role` ENUM('user', 'admin') DEFAULT 'user' COMMENT '角色：user普通用户，admin管理员',
    `status` ENUM('active', 'inactive', 'banned') DEFAULT 'active' COMMENT '状态',
    `create_time` DATETIME DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
    INDEX idx_username (`username`),
    INDEX idx_role (`role`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='用户表';

-- 病害知识库表
CREATE TABLE IF NOT EXISTS `diseases` (
    `id` INT AUTO_INCREMENT PRIMARY KEY COMMENT '病害ID',
    `crop_name` VARCHAR(50) NOT NULL COMMENT '作物名称',
    `disease_name` VARCHAR(100) NOT NULL COMMENT '病害名称',
    `disease_type` VARCHAR(50) DEFAULT NULL COMMENT '病害类型：真菌性、细菌性、病毒性、虫害',
    `symptom` TEXT COMMENT '症状描述',
    `cause` TEXT COMMENT '发病原因',
    `prevention` TEXT COMMENT '防治方法',
    `image_url` VARCHAR(255) DEFAULT NULL COMMENT '示例图片路径',
    `create_time` DATETIME DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
    INDEX idx_crop_name (`crop_name`),
    INDEX idx_disease_name (`disease_name`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='病害知识库表';

-- 识别记录表
CREATE TABLE IF NOT EXISTS `detect_records` (
    `id` INT AUTO_INCREMENT PRIMARY KEY COMMENT '记录ID',
    `user_id` INT NOT NULL COMMENT '用户ID',
    `image_url` VARCHAR(255) NOT NULL COMMENT '图片路径',
    `crop_name` VARCHAR(50) NOT NULL COMMENT '作物名称',
    `disease_name` VARCHAR(100) NOT NULL COMMENT '病害名称',
    `confidence` DECIMAL(5,2) NOT NULL COMMENT '置信度',
    `severity` ENUM('轻度', '中度', '重度') DEFAULT '轻度' COMMENT '严重程度',
    `suggestion` TEXT COMMENT '防治建议',
    `create_time` DATETIME DEFAULT CURRENT_TIMESTAMP COMMENT '识别时间',
    FOREIGN KEY (`user_id`) REFERENCES `users`(`id`) ON DELETE CASCADE,
    INDEX idx_user_id (`user_id`),
    INDEX idx_create_time (`create_time`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='识别记录表';

-- 反馈纠错表
CREATE TABLE IF NOT EXISTS `feedbacks` (
    `id` INT AUTO_INCREMENT PRIMARY KEY COMMENT '反馈ID',
    `record_id` INT NOT NULL COMMENT '关联记录ID',
    `user_id` INT NOT NULL COMMENT '反馈用户ID',
    `predicted_result` VARCHAR(100) NOT NULL COMMENT '原预测结果',
    `correct_result` VARCHAR(100) NOT NULL COMMENT '正确病害名称',
    `feedback_content` TEXT COMMENT '反馈说明',
    `status` ENUM('pending', 'approved', 'rejected') DEFAULT 'pending' COMMENT '状态',
    `create_time` DATETIME DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
    FOREIGN KEY (`record_id`) REFERENCES `detect_records`(`id`) ON DELETE CASCADE,
    FOREIGN KEY (`user_id`) REFERENCES `users`(`id`) ON DELETE CASCADE,
    INDEX idx_record_id (`record_id`),
    INDEX idx_status (`status`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='反馈纠错表';

-- 插入默认管理员账户 (密码: admin123)
INSERT INTO `users` (`username`, `password_hash`, `phone`, `role`, `status`) VALUES
('admin', 'pbkdf2:sha256:600000$salt$hash', '13800138000', 'admin', 'active');

-- 插入示例病害知识数据
INSERT INTO `diseases` (`crop_name`, `disease_name`, `disease_type`, `symptom`, `cause`, `prevention`, `image_url`) VALUES
('番茄', '番茄早疫病', '真菌性', '叶片出现暗褐色圆形病斑，有同心轮纹，后期病斑干枯破裂。果实受害后出现褐色凹陷病斑。', '高温高湿环境，病原菌在病残体上越冬，借风雨传播。', '1. 选择抗病品种 2. 轮作换茬 3. 加强田间管理 4. 发病初期喷洒代森锰锌或百菌清。', '/uploads/diseases/tomato_early_blight.jpg'),
('番茄', '番茄晚疫病', '真菌性', '叶片边缘出现暗绿色水浸状病斑，潮湿时表面产生白色霉层。果实出现褐色腐烂。', '低温高湿条件适宜发病，夜温10-15°C，湿度85%以上易发病。', '1. 加强通风透光 2. 控制浇水 3. 及时清除病叶 4. 喷洒甲霜灵或霜脲氰。', '/uploads/diseases/tomato_late_blight.jpg'),
('黄瓜', '黄瓜霜霉病', '真菌性', '叶片出现黄色多角形病斑，背面有灰黑色霉层，病斑逐渐扩大连片。', '湿度大、温度15-22°C时易发病，通过气流和雨水传播。', '1. 选择抗病品种 2. 合理密植 3. 控制温湿度 4. 喷洒甲霜灵或嘧菌酯。', '/uploads/diseases/cucumber_downy_mildew.jpg'),
('黄瓜', '黄瓜白粉病', '真菌性', '叶片表面出现白色粉状霉层，后期霉层变为灰白色，叶片枯黄。', '温度15-28°C，湿度50-80%时易发病，高温干燥时蔓延快。', '1. 加强通风 2. 增施磷钾肥 3. 喷洒三唑酮或嘧菌酯。', '/uploads/diseases/cucumber_powdery_mildew.jpg'),
('水稻', '稻瘟病', '真菌性', '叶瘟出现暗绿色水浸状斑点，穗颈瘟导致白穗，节瘟导致茎节变黑。', '气温24-28°C，湿度90%以上时易发病，偏施氮肥加重病情。', '1. 选用抗病品种 2. 合理施肥 3. 浅水勤灌 4. 喷洒三环唑或富士一号。', '/uploads/diseases/rice_blast.jpg'),
('水稻', '水稻纹枯病', '真菌性', '叶鞘和叶片出现云纹状病斑，表面有菌核，严重时植株倒伏。', '高温高湿，氮肥过多，田间郁闭时易发病。', '1. 合理密植 2. 控制氮肥 3. 及时晒田 4. 喷洒井冈霉素。', '/uploads/diseases/rice_sheath_blight.jpg'),
('小麦', '小麦锈病', '真菌性', '叶片和茎秆出现铁锈色孢子堆，分条锈、叶锈、杆锈三种类型。', '春季气温回升快，湿度大时易流行传播。', '1. 选用抗病品种 2. 加强田间管理 3. 喷洒三唑酮或丙环唑。', '/uploads/diseases/wheat_rust.jpg'),
('玉米', '玉米大斑病', '真菌性', '叶片出现梭形灰褐色大斑，潮湿时病斑表面产生黑色霉层。', '低温高湿条件适宜发病，连作地块发病严重。', '1. 轮作换茬 2. 选用抗病品种 3. 加强田间管理 4. 喷洒多菌灵或代森锰锌。', '/uploads/diseases/corn_northern_leaf_blight.jpg'),
('苹果', '苹果腐烂病', '真菌性', '枝干皮层出现红褐色水浸状病斑，后期病斑干缩凹陷，散发酒糟味。', '树势衰弱，伤口过多，冬季低温冻害后易发病。', '1. 加强栽培管理 2. 保护伤口 3. 及时刮除病斑 4. 涂抹福美砷或腐殖酸钠。', '/uploads/diseases/apple_canker.jpg'),
('葡萄', '葡萄霜霉病', '真菌性', '叶片出现黄色角形斑，背面有白色霜霉层，果实受害后干缩脱落。', '多雨潮湿，温度18-24°C时发病严重。', '1. 加强通风透光 2. 合理修剪 3. 喷洒甲霜灵或烯酰吗啉。', '/uploads/diseases/grape_downy_mildew.jpg'),
('棉花', '棉花枯萎病', '真菌性', '植株矮化，叶片黄化枯萎，维管束变褐，潮湿时出现粉红色霉层。', '连作地块发病重，土壤带菌传播，高温高湿加速发病。', '1. 轮作倒茬 2. 选用抗病品种 3. 土壤消毒 4. 喷洒多菌灵。', '/uploads/diseases/cotton_fusarium_wilt.jpg'),
('柑橘', '柑橘溃疡病', '细菌性', '叶片出现黄色晕圈病斑，隆起开裂呈火山口状，果实出现木栓化病斑。', '高温多雨，台风暴雨后易流行，伤口侵入为主。', '1. 严格检疫 2. 选用无病苗木 3. 加强栽培管理 4. 喷洒波尔多液或链霉素。', '/uploads/diseases/citrus_canker.jpg');
