bl_info = {
    "name": "Image Clicker",
    "author": "Marlin Development Team",
    "version": (1, 0, 0),
    "blender": (4, 1, 0),
    "location": "View3D > N-Panel > Image clicker",
    "description": "Tool to select and display images in the N-Panel",
    "category": "3D View",
}

import bpy
from bpy.props import StringProperty, PointerProperty
from bpy.types import Panel, Operator, PropertyGroup


class IMAGE_CLICKER_PG_Properties(PropertyGroup):
    """Property group to store the image path"""
    image_path: StringProperty(
        name="Image Path",
        description="Path to the selected image file",
        default="",
        maxlen=1024,
        subtype='FILE_PATH'
    )
    
    loaded_image: PointerProperty(
        name="Loaded Image",
        description="Reference to the loaded image",
        type=bpy.types.Image
    )


class IMAGE_CLICKER_OT_LoadImage(Operator):
    """Load the selected image"""
    bl_idname = "image_clicker.load_image"
    bl_label = "Load Image"
    bl_description = "Load the selected image file"
    
    def execute(self, context):
        props = context.scene.image_clicker_props
        
        if not props.image_path:
            self.report({'WARNING'}, "No image path specified")
            return {'CANCELLED'}
        
        try:
            # Load or reload the image
            image_name = bpy.path.basename(props.image_path)
            
            # Check if image is already loaded
            if image_name in bpy.data.images:
                image = bpy.data.images[image_name]
                image.reload()
            else:
                image = bpy.data.images.load(props.image_path)
            
            props.loaded_image = image
            self.report({'INFO'}, f"Image loaded: {image_name}")
            return {'FINISHED'}
            
        except Exception as e:
            self.report({'ERROR'}, f"Failed to load image: {str(e)}")
            return {'CANCELLED'}


class IMAGE_CLICKER_PT_Panel(Panel):
    """Panel in the N-Panel for Image Clicker"""
    bl_label = "Image Clicker"
    bl_idname = "IMAGE_CLICKER_PT_panel"
    bl_space_type = 'VIEW_3D'
    bl_region_type = 'UI'
    bl_category = 'Image clicker'
    
    def draw(self, context):
        layout = self.layout
        props = context.scene.image_clicker_props
        
        # File selector
        box = layout.box()
        box.label(text="Select Image File:", icon='FILE_IMAGE')
        box.prop(props, "image_path", text="")
        
        # Load button
        row = box.row()
        row.operator("image_clicker.load_image", text="Load Image", icon='IMPORT')
        
        # Display the loaded image
        if props.loaded_image:
            layout.separator()
            image_box = layout.box()
            image_box.label(text="Preview:", icon='IMAGE_DATA')
            
            # Display image name and dimensions
            image = props.loaded_image
            info_text = f"{image.name} ({image.size[0]}x{image.size[1]})"
            image_box.label(text=info_text)
            
            # Display the image using template_preview
            image_box.template_preview(props.loaded_image, show_buttons=False)


classes = (
    IMAGE_CLICKER_PG_Properties,
    IMAGE_CLICKER_OT_LoadImage,
    IMAGE_CLICKER_PT_Panel,
)


def register():
    """Register all classes and properties"""
    for cls in classes:
        bpy.utils.register_class(cls)
    
    bpy.types.Scene.image_clicker_props = PointerProperty(type=IMAGE_CLICKER_PG_Properties)


def unregister():
    """Unregister all classes and properties"""
    del bpy.types.Scene.image_clicker_props
    
    for cls in reversed(classes):
        bpy.utils.unregister_class(cls)


if __name__ == "__main__":
    register()
