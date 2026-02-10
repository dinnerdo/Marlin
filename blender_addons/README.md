# Image Clicker - Blender 4.1 Addon

## Description

This Blender addon adds a new tool called "Image Clicker" to the N-Panel in Blender 4.1. It allows users to select an image file and display it directly in the panel.

## Features

- **N-Panel Integration**: Adds a new tab called "Image clicker" in the 3D View N-Panel
- **File Selector**: Browse and select image files from your file system
- **Image Preview**: Display the selected image directly in the panel
- **Image Information**: Shows the image name and dimensions

## Installation

1. Open Blender 4.1
2. Go to `Edit` → `Preferences` → `Add-ons`
3. Click `Install...`
4. Navigate to and select `image_clicker.py`
5. Enable the addon by checking the checkbox next to "3D View: Image Clicker"

## Usage

1. In the 3D View, press `N` to open the N-Panel (if not already visible)
2. Click on the "Image clicker" tab
3. Click on the folder icon next to the "Select Image File" field
4. Browse and select an image file (supports common formats: PNG, JPG, BMP, TIFF, etc.)
5. Click "Load Image" to display the image in the panel
6. The image preview will appear below the file selector with its name and dimensions

## Supported Image Formats

- PNG
- JPEG/JPG
- BMP
- TIFF
- TGA
- And other formats supported by Blender

## Requirements

- Blender 4.1 or higher

## File Structure

```
blender_addons/
├── image_clicker.py    # Main addon script
└── README.md          # This file
```

## Technical Details

The addon consists of:
- **Property Group**: Stores the image path and loaded image reference
- **Operator**: Handles image loading functionality
- **Panel**: Displays the UI in the N-Panel

## License

This addon is part of the Marlin project and follows the same GPL license.

## Troubleshooting

### Image doesn't load
- Ensure the file path is correct and the file exists
- Check that the image format is supported by Blender
- Verify you have read permissions for the image file

### Addon doesn't appear
- Make sure the addon is enabled in Preferences → Add-ons
- Check that you're using Blender 4.1 or higher
- Try restarting Blender after installation
