import cv2
import mediapipe as mp
import numpy as np
import math
import time

# ===================BackgroundModel=====================

class BackgroundModel:
    def __init__(self):             
        self.background = None
        
    def capture(self, cap, frames_count=60):
        frames=[]
        for _ in range(frames_count): 
            ok,frame = cap.read();
            if not ok:
                continue
            frame = cv2.flip(frame,1)
            frames.append(frame)
        
            cv2.putText(frame,"Leave Frame -Capturing Background",(20,40),cv2.FONT_HERSHEY_SIMPLEX,.8,(255,255,255),2)
            
            cv2.imshow("RealityFrame" ,frame)
            cv2.waitKey(1)
        self.background = np.median(frames,axis = 0).astype(np.uint8)
    
    

class HandTracker:
    def __init__(self):             
        self.mp_hands = mp.solutions.hands
        self.hands = self.mp_hands.Hands(
            max_num_hands = 2,
            min_detection_confidence = 0.7,
            min_tracking_confidence = 0.7
            
        )
    def find(self,frame):
        rgb = cv2.cvtColor(frame,cv2.COLOR_BGR2RGB) 
        result = self.hands.process(rgb)
        hands = result.multi_hand_landmarks or []
        
        handedness = []
        
        if result.multi_handedness:
            for h in result.multi_handedness:
                handedness.append(h.classification [0].label)
            
        return hands,handedness 
    


def dist(a,b):
    return math.sqrt((a.x-b.x)**2 + (a.y-b.y)**2)  

def is_pinch(hand):
    return dist(hand.landmark[4],hand.landmark[8])<   dist(hand.landmark[0],hand.landmark[9])*0.35    
        
        
def left_hand_open(hand):
    tips = [8,12,16,20]
    pips = [6,10,14,18]
    return all(hand.landmark[t].y< hand.landmark[p].y for t,p in zip(tips,pips))

def person_mask(segmenter,frame):
    rgb = cv2.cvtColor(frame,cv2.COLOR_BGR2RGB)
    result = segmenter.process(rgb)
    mask = (result.segmentation_mask >.045).astype(np.uint8)*255
    return cv2.GaussianBlur(mask,(11,11),0)


def full_invisibility(frame, bg , mask):
    out = frame.copy()
    out[mask>0] = bg[mask>0]
    return out

def portal_invisibility(frame, bg ,hands):
    if(len(hands)<2):
        return frame
    h, w , _ = frame.shape
    pts=[]
    
    for hand in hands[:2]:
        for idx in [4,8]:
            lm = hand.landmark[idx]
            pts.append((int(lm.x*w),int(lm.y*h)))
    
    xs = [p[0] for p in pts]
    ys = [p[1] for p in pts]
    y1, y2 = max(0,min(ys)), min (h,max(ys))
    x1, x2 = max(0,min(xs)), min (w,max(xs))
    
    if x2-x1 <100 or y2-y1<80 :
        return frame
    
    out = frame.copy()
    out[y1:y2,x1:x2] = bg[y1:y2,x1:x2]
    
    cv2.rectangle(out,(x1,y1),(x2,y2),(0,255,255),2)
    
    return out
    
    
cap = cv2.VideoCapture(0)

bg_model = BackgroundModel()
bg_model.capture(cap)
segmenter = mp.solutions.selfie_segmentation.SelfieSegmentation(model_selection = 1)
tracker = HandTracker()

portal_mode = False

full_mode = False
last_toggle = 0

while True:
    
    ok,frame = cap.read()
    if not ok:
        break
    
    frame = cv2.flip(frame,1)
    hands,labels = tracker.find(frame) 
    
    now = time.time()   
    
    
    #partially invisibility by pinch
    if any(is_pinch(h) for h in hands):
        portal_mode = True


    # Full invisibilty by left hand open gesture
    
    for hand,label in zip(hands,labels):
        if label =="Left" and left_hand_open(hand):
            if now - last_toggle >1:
                full_mode = not full_mode
                last_toggle = now 
    
    output = frame.copy()
    
    if full_mode:
        mask = person_mask(segmenter,frame)
        output = full_invisibility(output,bg_model.background,mask)
        
    elif portal_mode:
        output = portal_invisibility(output,bg_model.background,hands)
    
    cv2.putText(output, f"FULL:{full_mode} PORTAL:{portal_mode}",(20,40),cv2.FONT_HERSHEY_SIMPLEX,0.8,(0,255,0),2)
    
    cv2.imshow("RealityFrame single file",output)
    
    key = cv2.waitKey(1) & 0xFF
    if key== ord("r"):
        portal_mode = False
    if key == ord("q"):
            break
        
    
cap.release()
cv2.destroyAllWindows()
        
    







