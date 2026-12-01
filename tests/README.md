# Pipeline tests

Reproduces the results reported in the main README and the case study.

```bash
pip install numpy pillow playwright
playwright install chromium
python3 generate_test_images.py   # writes 9 synthetic images to tests/images/
python3 run_pipeline_tests.py     # runs each through the app's analyzeUploadedImage()
```

The images are synthetic shapes ("phantoms"), not medical images. They check that the pipeline behaves as designed: it finds planted lesions, identifies their type, and rejects invalid input. They do not measure clinical accuracy.
