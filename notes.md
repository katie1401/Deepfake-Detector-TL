# Model testing notes

## Test images used
- face1.jpg: professional photo of a real person (Real)
- fake1.jpg: AI-generated face from thispersondoesnotexist.com (Fake)
- selfie1.jpg: ordinary real phone selfie (Real)
- video1.mp4: real phone video, 10 frames sampled (Real)

## Model 1: dima806/deepfake_vs_real_image_detection
- Correct: celebrity photo (Real 99.6%), AI face (Fake 99.8%)
- Wrong: all 10 real video frames (Fake ~99%), real selfie (Fake)
- Score: 2/13 correct
- Ruled out: JPEG compression, blur and low resolution. The real photo
  stayed Real under all three (tested with src/quality_test.py)
- Conclusion: very narrow idea of "real", probably learned from polished
  training photos (domain shift). Very overconfident (99% even when wrong).
  Not reliable for ordinary faces.

## Model 2: prithivMLmods/Deep-Fake-Detector-v2-Model
- Correct: celebrity photo (Realism 70%), 6/10 real video frames
- Wrong: AI face (Realism 68.9%), real selfie (Deepfake 67.7%), 4/10 video frames
- Score: 7/13 correct
- Less overconfident than model 1 (scores 57–90%, not 99%)
- Averaging the 10 video frames gives ~42% Deepfake → video verdict Real (correct)
- Chosen for the app for now.

## Caveats
- Only 13 test images, and only 1 fake. Too few to be sure.
  Proper evaluation with a larger test set is planned for Week 3.

  ## APP TESTS 
  - group photo (3 real people): 3 faces found → Uncertain, Real, Real
  - landscape: "No face found" (correct)