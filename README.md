---
title: Restaurant Menu AI
emoji: 🍽️
colorFrom: blue
colorTo: purple
sdk: docker
app_file: app.py
pinned: false
---

# 🍽️ Restaurant Menu AI

A powerful AI-powered web application that extracts menu items from restaurant menu images and generates beautiful food images using Stable Diffusion.

## Features

- 📄 **Menu Extraction**: Upload restaurant menu images and automatically extract menu items with prices, descriptions, and categories
- 🎨 **AI Image Generation**: Generate professional food images for each menu item using Stable Diffusion
- 🖥️ **Modern Web Interface**: Beautiful, responsive web interface with drag-and-drop functionality
- 🚀 **Fast API Backend**: High-performance FastAPI backend with async support
- 🐳 **Docker Ready**: Complete Docker setup for easy deployment

## Technology Stack

- **Backend**: FastAPI, Python 3.10
- **AI Models**: 
  - Google Gemini 1.5 Flash (for menu extraction)
  - Stable Diffusion v1.5 (for image generation)
- **Frontend**: HTML5, CSS3, JavaScript (Vanilla)
- **Image Processing**: PIL (Pillow)
- **Deep Learning**: PyTorch, Diffusers, Transformers

## Quick Start

### Local Development

1. **Clone the repository**
```bash
git clone <your-repo-url>
cd restaurant-menu-ai
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

3. **Set up environment variables**
```bash
export GEMINI_API_KEY="your-gemini-api-key"
```

4. **Create directories**
```bash
mkdir -p templates static
```

5. **Run the application**
```bash
python app.py
```

The application will be available at `http://localhost:7860`

### Docker Deployment

1. **Build the Docker image**
```bash
docker build -t restaurant-menu-ai .
```

2. **Run the container**
```bash
docker run -p 7860:7860 -e GEMINI_API_KEY="your-api-key" restaurant-menu-ai
```

### Hugging Face Spaces Deployment

1. **Upload all files to your Hugging Face Space**
2. **Set the environment variable `GEMINI_API_KEY` in your Space settings**
3. **The application will automatically deploy and be available on your Space URL**

## File Structure

```
restaurant-menu-ai/
├── app.py                 # FastAPI application
├── templates/
│   └── index.html        # Frontend interface
├── static/               # Static files (create if needed)
├── requirements.txt      # Python dependencies
├── Dockerfile           # Docker configuration
├── README.md           # This file
└── .gitignore          # Git ignore file
```

## API Endpoints

### `GET /`
Serves the main web interface

### `POST /extract-menu`
Extracts menu items from uploaded image
- **Input**: Multipart form data with image file
- **Output**: JSON array of menu items

### `POST /generate-images`
Generates AI images for menu items
- **Input**: JSON array of menu items
- **Output**: JSON array of menu items with generated images

### `GET /health`
Health check endpoint

## Configuration

### Environment Variables

- `GEMINI_API_KEY`: Your Google Gemini API key (required)
- `PORT`: Server port (default: 7860)

### Model Configuration

The application uses:
- **Gemini 1.5 Flash**: For menu text extraction
- **Stable Diffusion v1.5**: For food image generation

## Usage

1. **Upload Menu Image**: Drag and drop or click to upload a restaurant menu image
2. **Extract Menu Items**: The AI will automatically extract menu items with prices and descriptions
3. **Generate Images**: Click "Generate Food Images" to create AI-generated images for each dish
4. **View Results**: Browse the beautiful grid of menu items with generated food images

## Supported Image Formats

- JPEG (.jpg, .jpeg)
- PNG (.png)
- GIF (.gif)

## Performance Notes

- **CPU Mode**: Works on CPU but image generation will be slower
- **GPU Mode**: Requires CUDA-compatible GPU for faster image generation
- **Memory**: Requires at least 4GB RAM for optimal performance

## Troubleshooting

### Common Issues

1. **Model Loading Errors**: Ensure sufficient memory and stable internet for model downloads
2. **API Key Errors**: Verify your Gemini API key is valid and has sufficient quota
3. **Image Upload Errors**: Check file format and size (recommended < 10MB)

### Logs

The application provides detailed logging. Check console output for debugging information.

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is open source and available under the MIT License.

## Support

For issues and questions:
- Check the troubleshooting section
- Review the logs for error messages
- Open an issue on the repository

## Acknowledgments

- Google Gemini API for menu extraction
- Hugging Face Diffusers for image generation
- FastAPI for the web framework
- Stability AI for Stable Diffusion model