import com.garmin.monkeybrains.resourcecompiler.fonts.BMFont;
import com.garmin.monkeybrains.resourcecompiler.fonts.GarminFontObject;
import com.garmin.connectiq.common.devices.Device;
import java.nio.file.*;
import java.awt.image.BufferedImage;
import java.io.*;
import java.util.*;
public class PixelReport {
 public static void main(String[] args) throws Exception {
  var packer=new GarminFontObject(null,true);
  var pack=GarminFontObject.class.getDeclaredMethod("writeGlyph",DataOutputStream.class,BufferedImage.class,int.class,Device.Orientation.class,boolean.class);
  pack.setAccessible(true);
  for (int k=1;k<args.length;k++) {
   var path=Path.of(args[k]);
   var font=new BMFont();
   font.read(path.toFile());
   // Face-specific clocks share the name TimeFace.fnt. Keep each export separate.
   var dir=Path.of(args[0],Integer.toString(k-1));
   Files.createDirectories(dir);
   try (var list=Files.newBufferedWriter(dir.resolve("sizes.txt"))) {
    for(var glyph:font.getGlyphs()) {
     var src=font.getGlyph(null,glyph.id);
     var raw=new ByteArrayOutputStream();
     pack.invoke(packer,new DataOutputStream(raw),src,2,Device.Orientation.GFX_ORNTN_0,false);
     Files.write(dir.resolve(glyph.id+".bin"),raw.toByteArray());
     list.write(glyph.id+" "+src.getWidth()+" "+src.getHeight()+" "+packer.getGpuAlignedImageWidthByteSize(src.getWidth(),2)+"\n");
    }
   }
  }
 }
}
