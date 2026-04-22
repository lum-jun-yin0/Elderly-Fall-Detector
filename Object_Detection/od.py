from ultralytics import YOLO
import openvino as ov
import cv2
import notebook_utils as utils
import numpy as np
import time

def load_model(det_model_path, device, core):
    compiled_model = compile_model(det_model_path, device, core) #Uses CPU or GPU etc. to compile model
    det_model = YOLO(det_model_path.parent, task="detect") #Initializes a YOLO object detector pointing to the model’s folder.

    if det_model.predictor is None: #YOLO models usually have a predictor class responsible for handling inference. so this is just in case it doesnt have it.(Or so I heard)
        custom = {"conf": 0.8, "batch": 1, "save": False, "mode": "predict"}  # method defaults(arguments for stuff like confidence levels)
        args = {**det_model.overrides, **custom}
        det_model.predictor = det_model._smart_load("predictor")(overrides=args, _callbacks=det_model.callbacks)
        det_model.predictor.setup_model(model=det_model.model)

    det_model.predictor.model.ov_compiled_model = compiled_model #It attaches the OpenVINO compiled model to the YOLO predictor so that predictions will use OpenVINO instead.
    return det_model


def compile_model(det_model_path, device, core):
    det_ov_model = core.read_model(det_model_path) #Reads the openvino model file :)

    ov_config = {}
    if device != "CPU":
        None
    elif "GPU" in device or ("AUTO" in device and "GPU" in core.available_devices): #If device is GPU, it disables Winograd convolution (sometimes improves GPU performance / avoids precision issues).
        ov_config = {"GPU_DISABLE_WINOGRAD_CONVOLUTION": "YES"}
    det_compiled_model = core.compile_model(det_ov_model, device, ov_config)
    return det_compiled_model


def fall(cls_name, i, start, chad):
    i += 0.1
    timing = time.time() - start #Checks how much time has passed

    if timing > 3.0 and timing < 5.5: #This checks if 3s has passed and whether it is below 5.5s, as sometimes it detects the wrong stuff and doesnt detect it anymore for the next 1min+ or so, so I have this in place to cut out anything after 5.5s.
        if i > 1.5: #this is just the same thing as b4 but I wanted to create another safeguard right here.
            #Start calling function(Not Implemented)
            print("Calling Authorities")
            chad = True #Allows chatbot to begin.
            #End the call after everything is done
            i = 0.0
            start = None
    
    elif timing > 5.5: #For the above, if it passes 5.5s, it just resets everything
        i = 0.0
        start = None

    return i, start, chad



def run_object_detection(source=0, flip=False, skip_first_frames=0, name = str, block = str, location = str, unit = str, postal = str, det_model=None):
    i = 0.0
    player = None
    chad = False
    cuh = False
    try:
        # Create a video player to play with target fps.
        player = utils.VideoPlayer(source=source, flip=flip, fps=60, skip_first_frames=skip_first_frames)
        # Start capturing.
        player.start()

        #The popup to show the model detecting stuff
        title = "Press ESC to Exit"
        cv2.namedWindow(winname=title, flags=cv2.WINDOW_GUI_NORMAL | cv2.WINDOW_AUTOSIZE) #Creates seperate window to show the detections

        while cuh == False or chad == False:
            # Grab the frame.
            frame = player.next()
            if frame is None:
                print("Source ended")
                break
            # If the frame is larger than full HD, reduce size to improve the performance.
            scale = 1280 / max(frame.shape)
            if scale < 1:
                frame = cv2.resize(
                    src=frame,
                    dsize=None,
                    fx=scale,
                    fy=scale,
                    interpolation=cv2.INTER_AREA,
                )
            # Get the results.
            input_image = np.array(frame)
            detections = det_model(input_image, verbose=False, conf=0.85)
            for r in detections:
                boxes = r.boxes  # Boxes object with xyxy, confidence, class
                names = det_model.names  # Class names (dict)

                for box in boxes:
                    # Bounding box in xyxy format (pixels)
                    x1, y1, x2, y2 = box.xyxy[0].tolist()
                    
                    # Confidence
                    conf = float(box.conf[0])
                    
                    # Class id and name
                    cls_id = int(box.cls[0])
                    cls_name = names[cls_id]

                    if cls_name == "Fall-Detected":
                        if i == 0.0:
                            start = time.time() #Starts the stop watch
                        i, start, chad = fall(cls_name, i, start, chad) #starts checking for shit(look above)

                        print("Chad: " + str(chad))
                    #print(f"Detected {cls_name} with {conf:.2f} confidence at [{x1},{y1},{x2},{y2}]")
            if chad == True:
                print("it worked")
                break
            frame = detections[0].plot()

            # Use this workaround if there is flickering.
            cv2.imshow(winname=title, mat=frame)
            key = cv2.waitKey(1) #This waits for a key press
            # escape = 27
            if key == 27:
                cuh = True #Breaks the loop, since (Look above at the while loop)
                break
        print("Broke out")
    # ctrl-c
    except KeyboardInterrupt:
        print("Interrupted")
    # any different error
    except RuntimeError as e:
        print(e)
    finally:
        if player is not None:
            # Stop capturing.
            player.stop()
            cv2.destroyAllWindows()
        return chad, cuh #Returns this values for use ltr