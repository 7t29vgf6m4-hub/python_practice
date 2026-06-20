class Task:
     def __init__(self,name,kigen,yuusendo,zyoutai):
             self.name=name
             self.kigen=kigen
             self.yuusendo=yuusendo
             self.zyoutai=zyoutai
     def kannryouhe(self):
             self.zyoutai="完了"
     
         
kannryousuu=0

aiueo="開始"

import os
import pickle

try:
    with open("data.pkl", "rb") as f:
        task = pickle.load(f)
except:
    task = []
while aiueo=="開始":

 print("To do アプリ")

 kinou={1:"タスク追加",2:"タスク一覧",3:"タスク完了",4:"タスク削除",5:"統計表示",6:"終了"}

 for i in range(6):
     print(i+1,kinou[i+1])
 print("番号を入力してください")

 N=int(input())
 if N == 1:
    print("タスク名を入力してください")
    name=input()
    
    print("締め切り日を入力してください")
    kigen=input()

    print("1～5の優先度を入力してください")
    yuusendo=int(input())
    
    zyoutai="未完了"

    task.append(Task(name,kigen,yuusendo,zyoutai))

    print("登録しました")

 elif N == 2:
    if len(task)==0:
        print("タスクはありません")
    else:
        for i in range(len(task)):
           print(i+1,task[i].name)
           print("締切:",task[i].kigen)
           print("優先度:",task[i].yuusendo)
           print("状態:",task[i].zyoutai)

 elif N == 3:
    if len(task)==0:
        print("タスクはありません")
    else:
        print("完了にしたい番号を選んでください")
        kazu=int(input())
        task[kazu-1].kannryouhe()

 elif N == 4:
    if len(task)==0:
        print("タスクはありません")
    else:   
        print("削除したい番号を選んでください")
        kazu=int(input())
        task.pop(kazu-1)

 elif N ==5:
    print("総タスク数:",len(task))

    kannryousuu=0
    for z in task:
        if z.zyoutai=="完了":
            kannryousuu += 1
        
    print("完了数:",kannryousuu)
    print("未完了:",len(task)-kannryousuu)
    if len(task)==0:
        print("完了率:0%")
    else:
        print("完了率:",kannryousuu * 100 // len(task))
    max_yuusen = 0
    max_name=[]
    for x in task:
       if x.zyoutai=="未完了": 
           if max_yuusen < x.yuusendo:
               max_yuusen=x.yuusendo
               max_name=[]
               max_name.append(x.name)
           elif max_yuusen==x.yuusendo:
               max_name.append(x.name)
    if max_name==[]:
       print("すべて完了しています")
    else:
        print("最優先タスク:",*max_name)

 elif N == 6:
    with open('data.pkl', 'wb') as f:  
     pickle.dump(task, f)

    aiueo="終了"
    print("終了")

 else:
    print("その選択はありません")
