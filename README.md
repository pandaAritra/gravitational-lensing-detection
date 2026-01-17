# Gravitational Lens Detection - CNN Model

## Overview
This project implements a Convolutional Neural Network (CNN) for automated detection and classification of gravitational lenses in astronomical images. The model leverages deep learning to identify strong gravitational lensing phenomena, which is crucial for cosmological studies and dark matter research.

## Features
- **CNN-based Detection**: Deep learning model trained on labeled astronomical imagery
- **High Accuracy**: Optimized architecture for precise lens identification
- **Lightweight Models**: Multiple model variants for different computational requirements
- **Comprehensive Dataset**: Curated training, validation, and test datasets

## Project Structure
```
├── best_model.h5                 # Best performing model
├── collect.py                    # Data collection utility
├── csvcreator.py                 # CSV generation tools
├── image_labels.csv              # Image annotations
├── images.csv                    # Image metadata
├── training_artifacts/           # Training history and metrics
│   ├── gravitational_lens_model.h5
│   ├── training_history.csv
│   └── test_metrics.csv
├── cleaned_DataLEns/             # Processed training dataset
├── images/                       # Image resources
└── *.ipynb                       # Analysis and experimentation notebooks
```

## Getting Started

### Requirements
- Python 3.7+
- TensorFlow/Keras
- NumPy, Pandas, Matplotlib
- Scikit-learn

### Training
The model can be trained using the provided notebooks:
- `Model1.ipynb` - Primary training pipeline
- `GLensMNV3 (1).ipynb` - Advanced model variants

### Evaluation
Test metrics and performance data are available in `training_artifacts/test_metrics.csv`

## Results
- **Test Accuracy**: Available in training artifacts
- **Model Size**: ~36MB (optimized for inference)

## Future Scope: Edge AI Deployment

### Quantization
- [ ] Convert full-precision models to INT8/FP16 format
- [ ] Implement post-training quantization (PTQ)
- [ ] Develop quantization-aware training (QAT) pipeline
- [ ] Target 4-8x model compression while maintaining accuracy

### Edge Deployment
- [ ] ONNX model conversion for cross-platform compatibility
- [ ] TensorFlow Lite optimization for mobile/embedded devices
- [ ] Integration with edge devices (Raspberry Pi, NVIDIA Jetson)
- [ ] Real-time inference on edge hardware (<100ms latency)
- [ ] Offline detection capabilities for remote observations

### Performance Optimization
- [ ] Pruning of redundant neurons/connections
- [ ] Knowledge distillation for lightweight models
- [ ] Batch processing optimization for edge devices
- [ ] Power consumption analysis and optimization

## Usage
```python
import tensorflow as tf
model = tf.keras.models.load_model('best_model.h5')
# Use model for inference
```

## Contributing
Contributions are welcome! Please feel free to submit pull requests for improvements.

## License
[Add appropriate license]

## References
- Gravitational lensing detection in astronomical surveys
- CNN architectures for image classification
- Edge AI deployment best practices
