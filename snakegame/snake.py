import cvzone
import math
import random
import cv2
import numpy as np
from cvzone.HandTrackingModule import HandDetector
cap = cv2.VideoCapture(0)
cap.set(3, 1280)
cap.set(4, 720)

detector = HandDetector(detectionCon=0.8, maxHands=1, modelPath="hand_landmarker.task")

class SnakeGameClass:
    def __init__(self,pathFood):
        self.points=[]
        self.lengths=[]
        self.currentlength=0
        self.allowedlength=200
        self.previousHead=0,0

        self.imgFood=cv2.imread(pathFood,cv2.IMREAD_UNCHANGED)
        self.imgFood=cv2.resize(self.imgFood,(50,50))
        self.hFood,self.wFood,_=self.imgFood.shape
        self.FoodPoint=0,0
        self.randomFoodLocation()

        self.score = 0
        self.gameOver=False

    def randomFoodLocation(self):
        self.FoodPoint=random.randint(100,400),random.randint(100,300)
        print("坐标",self.FoodPoint)
    
    def update(self,imgMain,currentHead):

        if self.gameOver:
            cvzone.putTextRect(imgMain,"Game Over",[300,400],scale=7,thickness=5,offset=20)
            cvzone.putTextRect(imgMain,f'Your Score:{self.score}',[300,550],scale=7,thickness=5,offset=20)
        else:

            px,py=self.previousHead
            cx,cy=currentHead 

            self.points.append([cx,cy])
            distance=math.hypot(cx-px,cy-py)
            self.lengths.append(distance)
            self.currentlength+=distance
            self.previousHead=cx,cy

            if self.currentlength>self.allowedlength:
                for  i,length in enumerate(self.lengths):
                    self.currentlength-=length
                    self.lengths.pop(i)
                    self.points.pop(i)
                    if self.currentlength<self.allowedlength:
                        break

            rx,ry=self.FoodPoint
            if rx-self.wFood//2<cx<rx+self.wFood//2 and ry-self.hFood//2<cy<ry+self.hFood//2:
                self.randomFoodLocation()
                self.allowedlength+=50  
                self.score+=1
                print(self.score)

        
            if self.points:
                for i,point in enumerate(self.points):
                    if i!=0:
                        cv2.line(imgMain,self.points[i-1],self.points[i],(0,0,255),20)
                cv2.circle(imgMain, self.points[-1], 20, (200, 0, 200), cv2.FILLED)

            imgMain=cvzone.overlayPNG(imgMain,self.imgFood,(rx-self.wFood//2,ry-self.hFood//2))
            cvzone.putTextRect(imgMain,f'Score:{self.score}',[50,80],scale=3,thickness=3,offset=10)

            pts = np.array(self.points[:-2],np.int32)
            pts = pts.reshape((-1,1,2))
            cv2.polylines(imgMain,[pts],False,(0,200,0),3)
            minDist = cv2.pointPolygonTest(pts,(cx,cy),True)
            print(minDist)

            if  len(self.points)>15 and minDist>-1 and minDist<1:
                print("Hit")
                self.gameOver=True
                self.points=[]
                self.lengths=[]
                self.currentlength=0
                self.allowedlength=200
                self.previousHead=0,0
                self.randomFoodLocation()
            
        return imgMain

game=SnakeGameClass("Donut.png")
   
while True:
    success, img = cap.read()
    img = cv2.flip(img, 1)
    hand,img=detector.findHands(img, flipType=False)
      

    if hand:
        lmList = hand[0]['lmList']
        pointIndex = lmList[8][0:2]
        img=game.update(img, pointIndex)
    
    
    cv2.imshow("Image", img)
    key =cv2.waitKey(1) & 0xFF
    if key ==ord('r'):
        game.gameOver=False
        game.score=0
        game.points=[]
        game.lengths=[]
        game.currentlength=0
        game.allowedlength=200
        game.previousHead=0,0
        game.randomFoodLocation()
    if key== ord('q'):
            break
    
cap.release()
cv2.destroyAllWindows()
