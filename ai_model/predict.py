"""
AI 病虫害识别预测模块
支持 MobileNetV2 和 ResNet50 模型
"""
import os
import torch
import torch.nn as nn
from torchvision import transforms, models
from PIL import Image
import json

# 模型配置
MODEL_CONFIG = {
    "mobilenet_v2": {
        "input_size": 224,
        "model_class": models.mobilenet_v2,
        "weights_name": "DEFAULT",
        "classifier_layer": lambda model: model.classifier
    },
    "resnet50": {
        "input_size": 224,
        "model_class": models.resnet50,
        "weights_name": "DEFAULT",
        "classifier_layer": lambda model: model.fc
    }
}


class DiseaseClassifier:
    def __init__(self, model_path: str = "model.pth", model_type: str = "mobilenet_v2"):
        self.model_path = model_path
        self.model_type = model_type
        self.device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
        self.labels = self._load_labels()
        self.num_classes = len(self.labels)
        self.model = None
        self.transform = None
        
    def _load_labels(self) -> list:
        labels_path = os.path.join(os.path.dirname(__file__), "labels.txt")
        if os.path.exists(labels_path):
            with open(labels_path, "r", encoding="utf-8") as f:
                return [line.strip() for line in f if line.strip()]
        return []
    
    def _get_transform(self):
        config = MODEL_CONFIG.get(self.model_type, MODEL_CONFIG["mobilenet_v2"])
        return transforms.Compose([
            transforms.Resize((config["input_size"], config["input_size"])),
            transforms.ToTensor(),
            transforms.Normalize(
                mean=[0.485, 0.456, 0.406],
                std=[0.229, 0.224, 0.225]
            )
        ])
    
    def load_model(self):
        if not os.path.exists(self.model_path):
            print(f"警告: 模型文件 {self.model_path} 不存在，使用模拟模式")
            return False
        
        config = MODEL_CONFIG.get(self.model_type, MODEL_CONFIG["mobilenet_v2"])
        
        try:
            if self.model_type == "mobilenet_v2":
                model = models.mobilenet_v2(weights=config["weights_name"])
                model.classifier[1] = nn.Linear(model.last_channel, self.num_classes)
            else:
                model = models.resnet50(weights=config["weights_name"])
                model.fc = nn.Linear(model.fc.in_features, self.num_classes)
            
            model.load_state_dict(torch.load(self.model_path, map_location=self.device))
            model.to(self.device)
            model.eval()
            self.model = model
            self.transform = self._get_transform()
            print(f"成功加载模型: {self.model_type}")
            return True
        except Exception as e:
            print(f"模型加载失败: {e}，使用模拟模式")
            return False
    
    def predict(self, image_path: str) -> dict:
        if self.model is None:
            return self._mock_predict(image_path)
        
        try:
            image = Image.open(image_path).convert("RGB")
            input_tensor = self.transform(image).unsqueeze(0).to(self.device)
            
            with torch.no_grad():
                outputs = self.model(input_tensor)
                probabilities = torch.softmax(outputs, dim=1)
                confidence, predicted = torch.max(probabilities, 1)
            
            confidence_value = probabilities[0][predicted[0]].item() * 100
            predicted_class = self.labels[predicted[0]]
            
            crop_name, disease_name = self._parse_disease_name(predicted_class)
            severity = self._calculate_severity(confidence_value, disease_name)
            suggestion = self._get_suggestion(disease_name)
            
            return {
                "crop_name": crop_name,
                "disease_name": disease_name,
                "confidence": round(confidence_value, 2),
                "severity": severity,
                "suggestion": suggestion
            }
        except Exception as e:
            print(f"预测错误: {e}")
            return self._mock_predict(image_path)
    
    def _parse_disease_name(self, disease_label: str) -> tuple:
        if "健康" in disease_label or "无病害" in disease_label:
            return disease_label.replace("（", "(").replace("）", ")").split("(")[0], disease_label
        
        crop_keywords = {
            "番茄": "番茄", "黄瓜": "黄瓜", "水稻": "水稻", "小麦": "小麦",
            "玉米": "玉米", "苹果": "苹果", "葡萄": "葡萄", "棉花": "棉花",
            "柑橘": "柑橘", "大豆": "大豆"
        }
        
        crop_name = "未知作物"
        for keyword, crop in crop_keywords.items():
            if keyword in disease_label:
                crop_name = crop
                break
        
        return crop_name, disease_label
    
    def _calculate_severity(self, confidence: float, disease_name: str) -> str:
        if "健康" in disease_name or "无病害" in disease_name:
            return "轻度"
        
        if confidence >= 85:
            return "重度"
        elif confidence >= 70:
            return "中度"
        else:
            return "轻度"
    
    def _get_suggestion(self, disease_name: str) -> str:
        suggestions = {
            "番茄早疫病": "及时清除病叶，保持通风透光，喷洒代森锰锌或百菌清。",
            "番茄晚疫病": "立即清除病株，控制浇水，加强通风，喷洒甲霜灵或霜脲氰。",
            "黄瓜霜霉病": "摘除病叶，喷洒甲霜灵或嘧菌酯，控制湿度。",
            "黄瓜白粉病": "喷洒三唑酮或嘧菌酯，注意通风，控制氮肥。",
            "水稻稻瘟病": "立即喷洒三环唑或富士一号，浅水勤灌，增施磷钾肥。",
            "水稻纹枯病": "加强田间管理，适度晒田，喷洒井冈霉素。",
            "小麦锈病": "及时喷洒三唑酮或丙环唑，加强肥水管理。",
            "玉米大斑病": "加强田间通风透光，喷洒多菌灵或代森锰锌。",
            "苹果腐烂病": "及时刮除病斑，涂抹福美砷或腐殖酸钠。",
            "葡萄霜霉病": "加强通风透光，喷洒甲霜灵或烯酰吗啉。",
            "棉花枯萎病": "轮作倒茬，土壤消毒，喷洒多菌灵。",
            "柑橘溃疡病": "加强检疫，喷洒波尔多液或链霉素。",
        }
        
        return suggestions.get(disease_name, "建议咨询当地农业技术部门获取专业指导。")
    
    def _mock_predict(self, image_path: str) -> dict:
        import random
        
        mock_results = [
            ("番茄", "番茄早疫病", "中度", "建议及时清除病叶，保持通风透光，合理施肥。"),
            ("番茄", "番茄晚疫病", "重度", "病情较重，建议立即清除病株，控制浇水。"),
            ("黄瓜", "黄瓜霜霉病", "中度", "及时摘除病叶，喷洒甲霜灵或嘧菌酯。"),
            ("黄瓜", "黄瓜白粉病", "轻度", "轻度感染，建议喷洒三唑酮，注意通风。"),
            ("水稻", "稻瘟病", "重度", "高风险病害！立即喷洒三环唑，浅水勤灌。"),
            ("水稻", "水稻纹枯病", "中度", "加强田间管理，适度晒田，喷洒井冈霉素。"),
            ("小麦", "小麦锈病", "中度", "及时喷洒三唑酮或丙环唑。"),
            ("玉米", "玉米大斑病", "轻度", "加强田间通风透光，喷洒多菌灵。"),
            ("苹果", "苹果腐烂病", "重度", "及时刮除病斑，涂抹福美砷。"),
            ("葡萄", "葡萄霜霉病", "中度", "加强通风透光，喷洒甲霜灵。"),
            ("棉花", "棉花枯萎病", "重度", "严重病害！建议轮作倒茬，土壤消毒。"),
            ("柑橘", "柑橘溃疡病", "中度", "加强检疫，喷洒波尔多液。"),
            ("番茄", "健康（无病害）", "轻度", "恭喜！您的作物目前生长健康。"),
            ("黄瓜", "健康（无病害）", "轻度", "恭喜！您的作物目前生长健康。"),
        ]
        
        crop, disease, severity, suggestion = random.choice(mock_results)
        confidence = round(random.uniform(75.0, 99.5), 1)
        
        return {
            "crop_name": crop,
            "disease_name": disease,
            "confidence": confidence,
            "severity": severity,
            "suggestion": suggestion
        }


# 单例模式
_classifier_instance = None

def get_classifier(model_path: str = "model.pth", model_type: str = "mobilenet_v2") -> DiseaseClassifier:
    global _classifier_instance
    if _classifier_instance is None:
        _classifier_instance = DiseaseClassifier(model_path, model_type)
        _classifier_instance.load_model()
    return _classifier_instance


def predict_image(image_path: str, model_path: str = "model.pth", model_type: str = "mobilenet_v2") -> dict:
    classifier = get_classifier(model_path, model_type)
    return classifier.predict(image_path)


if __name__ == "__main__":
    classifier = DiseaseClassifier()
    result = classifier.predict("test.jpg")
    print(json.dumps(result, ensure_ascii=False, indent=2))
