"""
AI 病虫害识别模型训练脚本
支持 MobileNetV2 和 ResNet50 模型
"""
import os
import torch
import torch.nn as nn
import torch.optim as optim
from torch.utils.data import DataLoader
from torchvision import transforms, models
from torchvision.datasets import ImageFolder
import json
import argparse


class DiseaseTrainer:
    def __init__(
        self,
        data_dir: str = "./dataset",
        model_type: str = "mobilenet_v2",
        num_epochs: int = 20,
        batch_size: int = 32,
        learning_rate: float = 0.001,
        num_workers: int = 4
    ):
        self.data_dir = data_dir
        self.model_type = model_type
        self.num_epochs = num_epochs
        self.batch_size = batch_size
        self.learning_rate = learning_rate
        self.num_workers = num_workers
        
        self.device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
        self.labels = self._load_labels()
        self.num_classes = len(self.labels)
        self.model = None
        self.train_loader = None
        self.val_loader = None
        
    def _load_labels(self) -> list:
        labels_path = os.path.join(os.path.dirname(__file__), "labels.txt")
        if os.path.exists(labels_path):
            with open(labels_path, "r", encoding="utf-8") as f:
                return [line.strip() for line in f if line.strip()]
        
        if os.path.exists(self.data_dir):
            return sorted([d for d in os.listdir(self.data_dir) if os.path.isdir(os.path.join(self.data_dir, d))])
        return []
    
    def _get_transforms(self):
        train_transform = transforms.Compose([
            transforms.Resize((256, 256)),
            transforms.RandomResizedCrop(224),
            transforms.RandomHorizontalFlip(),
            transforms.RandomVerticalFlip(),
            transforms.ColorJitter(brightness=0.2, contrast=0.2, saturation=0.2),
            transforms.ToTensor(),
            transforms.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225])
        ])
        
        val_transform = transforms.Compose([
            transforms.Resize((256, 256)),
            transforms.CenterCrop(224),
            transforms.ToTensor(),
            transforms.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225])
        ])
        
        return train_transform, val_transform
    
    def _build_model(self):
        if self.model_type == "mobilenet_v2":
            self.model = models.mobilenet_v2(weights=models.MobileNet_V2_Weights.DEFAULT)
            self.model.classifier[1] = nn.Linear(self.model.last_channel, self.num_classes)
        elif self.model_type == "resnet50":
            self.model = models.resnet50(weights=models.ResNet50_Weights.DEFAULT)
            self.model.fc = nn.Linear(self.model.fc.in_features, self.num_classes)
        else:
            raise ValueError(f"不支持的模型类型: {self.model_type}")
        
        self.model = self.model.to(self.device)
    
    def _prepare_data(self):
        train_transform, val_transform = self._get_transforms()
        
        train_dir = os.path.join(self.data_dir, "train")
        val_dir = os.path.join(self.data_dir, "val")
        
        if os.path.exists(train_dir):
            train_dataset = ImageFolder(train_dir, transform=train_transform)
            self.train_loader = DataLoader(
                train_dataset,
                batch_size=self.batch_size,
                shuffle=True,
                num_workers=self.num_workers,
                pin_memory=True
            )
        
        if os.path.exists(val_dir):
            val_dataset = ImageFolder(val_dir, transform=val_transform)
            self.val_loader = DataLoader(
                val_dataset,
                batch_size=self.batch_size,
                shuffle=False,
                num_workers=self.num_workers,
                pin_memory=True
            )
    
    def _train_epoch(self, criterion, optimizer):
        self.model.train()
        running_loss = 0.0
        correct = 0
        total = 0
        
        for batch_idx, (inputs, targets) in enumerate(self.train_loader):
            inputs, targets = inputs.to(self.device), targets.to(self.device)
            
            optimizer.zero_grad()
            outputs = self.model(inputs)
            loss = criterion(outputs, targets)
            loss.backward()
            optimizer.step()
            
            running_loss += loss.item()
            _, predicted = outputs.max(1)
            total += targets.size(0)
            correct += predicted.eq(targets).sum().item()
        
        return running_loss / len(self.train_loader), 100. * correct / total
    
    def _validate(self, criterion):
        self.model.eval()
        running_loss = 0.0
        correct = 0
        total = 0
        
        with torch.no_grad():
            for inputs, targets in self.val_loader:
                inputs, targets = inputs.to(self.device), targets.to(self.device)
                outputs = self.model(inputs)
                loss = criterion(outputs, targets)
                
                running_loss += loss.item()
                _, predicted = outputs.max(1)
                total += targets.size(0)
                correct += predicted.eq(targets).sum().item()
        
        return running_loss / len(self.val_loader), 100. * correct / total
    
    def train(self, save_path: str = "model.pth"):
        print(f"使用设备: {self.device}")
        print(f"训练类别数: {self.num_classes}")
        print(f"类别列表: {self.labels}")
        
        if not self.labels:
            print("错误: 未找到标签数据，请确保 labels.txt 存在")
            return
        
        self._build_model()
        self._prepare_data()
        
        if self.train_loader is None:
            print("错误: 未找到训练数据，请确保 data_dir/train 目录存在")
            return
        
        criterion = nn.CrossEntropyLoss()
        optimizer = optim.Adam(self.model.parameters(), lr=self.learning_rate)
        scheduler = optim.lr_scheduler.StepLR(optimizer, step_size=7, gamma=0.1)
        
        best_acc = 0.0
        history = []
        
        for epoch in range(self.num_epochs):
            train_loss, train_acc = self._train_epoch(criterion, optimizer)
            
            val_loss, val_acc = 0, 0
            if self.val_loader:
                val_loss, val_acc = self._validate(criterion)
            
            scheduler.step()
            
            print(f"Epoch [{epoch+1}/{self.num_epochs}] "
                  f"Train Loss: {train_loss:.4f}, Train Acc: {train_acc:.2f}% | "
                  f"Val Loss: {val_loss:.4f}, Val Acc: {val_acc:.2f}%")
            
            history.append({
                "epoch": epoch + 1,
                "train_loss": train_loss,
                "train_acc": train_acc,
                "val_loss": val_loss,
                "val_acc": val_acc
            })
            
            if val_acc > best_acc:
                best_acc = val_acc
                torch.save(self.model.state_dict(), save_path)
                print(f"  保存最佳模型到 {save_path}")
        
        history_path = save_path.replace(".pth", "_history.json")
        with open(history_path, "w", encoding="utf-8") as f:
            json.dump(history, f, indent=2, ensure_ascii=False)
        
        print(f"训练完成！最佳验证准确率: {best_acc:.2f}%")
        return history


def main():
    parser = argparse.ArgumentParser(description="农作物病虫害识别模型训练")
    parser.add_argument("--data_dir", type=str, default="./dataset", help="数据集目录")
    parser.add_argument("--model_type", type=str, default="mobilenet_v2", 
                        choices=["mobilenet_v2", "resnet50"], help="模型类型")
    parser.add_argument("--epochs", type=int, default=20, help="训练轮数")
    parser.add_argument("--batch_size", type=int, default=32, help="批次大小")
    parser.add_argument("--lr", type=float, default=0.001, help="学习率")
    parser.add_argument("--save_path", type=str, default="model.pth", help="模型保存路径")
    parser.add_argument("--num_workers", type=int, default=4, help="数据加载线程数")
    
    args = parser.parse_args()
    
    trainer = DiseaseTrainer(
        data_dir=args.data_dir,
        model_type=args.model_type,
        num_epochs=args.epochs,
        batch_size=args.batch_size,
        learning_rate=args.lr,
        num_workers=args.num_workers
    )
    
    trainer.train(save_path=args.save_path)


if __name__ == "__main__":
    main()
