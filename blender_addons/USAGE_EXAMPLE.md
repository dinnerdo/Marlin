# Image Clicker Addon - Usage Example

## What the addon provides:

### 1. N-Panel Tab
The addon creates a new tab in the N-Panel called "Image clicker"

### 2. User Interface Components

#### File Selector Section:
```
┌─────────────────────────────────────────┐
│ Select Image File: [📁]                │
│ [                                    ]  │ ← Path input field
│ [ Load Image ]                         │ ← Load button
└─────────────────────────────────────────┘
```

#### Image Preview Section (appears after loading):
```
┌─────────────────────────────────────────┐
│ Preview: [🖼]                           │
│ image_name.png (1920x1080)             │ ← Image info
│                                        │
│    [    Image Preview Display    ]    │ ← Actual image preview
│                                        │
└─────────────────────────────────────────┘
```

## Step-by-Step Usage:

1. **Open N-Panel**: Press 'N' in the 3D View
2. **Find Tab**: Click on "Image clicker" tab
3. **Select File**: Click the folder icon or type a path
4. **Load Image**: Click "Load Image" button
5. **View Preview**: The image appears below with its dimensions

## Code Features:

- **Automatic Image Management**: Reloads if image is already in Blender
- **Error Handling**: Shows warnings/errors for invalid files
- **Clean UI**: Uses Blender's native UI components
- **Template Preview**: Uses Blender's built-in image preview widget

## Technical Implementation:

### Property Storage:
- `image_path`: Stores the file path to the selected image
- `loaded_image`: Stores reference to the loaded Blender image datablock

### Operator:
- `image_clicker.load_image`: Loads the image into Blender's data

### Panel:
- `IMAGE_CLICKER_PT_Panel`: Draws the UI in the N-Panel

## Supported Operations:

1. **Browse Files**: Native file browser integration
2. **Load Images**: Supports all Blender-compatible image formats
3. **Reload Images**: Automatically reloads if image already exists
4. **Preview Display**: Shows image with dimensions
5. **Error Messages**: User-friendly error reporting

## Example Workflow:

```python
# When user selects a file: /path/to/my_image.png
# And clicks "Load Image"

# The addon will:
1. Check if path is valid
2. Load the image into Blender
3. Store reference to the image
4. Display the preview in the panel
5. Show image name and dimensions
```

## Benefits:

- **Quick Image Reference**: View images without leaving Blender
- **No External Viewers**: Everything in the N-Panel
- **Simple Interface**: Just select and view
- **Integration**: Uses Blender's native systems
