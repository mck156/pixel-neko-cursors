using System;
using System.Collections.Generic;
using System.IO;
using System.Text;

namespace PixelNeko
{
    /// <summary>
    /// Replaces exact RGB colours inside 32-bit CUR and RIFF/ACON ANI files.
    /// Only pixel bytes change: structure, sizes, hotspots and animation timing stay identical.
    /// </summary>
    public static class Recolor
    {
        public static byte[] Cur(byte[] data, int[] fromRgb, int[] toRgb)
        {
            if (data == null || data.Length < 6) throw new InvalidDataException("CUR data is too short.");
            int type = BitConverter.ToUInt16(data, 2);
            int count = BitConverter.ToUInt16(data, 4);
            if (type != 2) throw new InvalidDataException("Not a CUR file (type=" + type + ").");
            if (count == 0) throw new InvalidDataException("CUR file has no images.");
            Dictionary<int, int> map = BuildMap(fromRgb, toRgb);
            byte[] result = (byte[])data.Clone();
            for (int i = 0; i < count; i++)
            {
                int entry = 6 + i * 16;
                if (entry + 16 > result.Length) throw new InvalidDataException("CUR directory entry is out of range.");
                int bytesInRes = BitConverter.ToInt32(data, entry + 8);
                int imageOffset = BitConverter.ToInt32(data, entry + 12);
                if (bytesInRes < 40 || imageOffset < 6 || imageOffset + bytesInRes > result.Length)
                    throw new InvalidDataException("CUR image is out of range.");
                if (bytesInRes >= 8 && data[imageOffset] == 0x89 && data[imageOffset + 1] == 0x50 &&
                    data[imageOffset + 2] == 0x4E && data[imageOffset + 3] == 0x47)
                    throw new InvalidDataException("PNG-compressed cursor images are not supported.");
                int headerSize = BitConverter.ToInt32(data, imageOffset);
                int width = BitConverter.ToInt32(data, imageOffset + 4);
                int height2 = BitConverter.ToInt32(data, imageOffset + 8);
                int bitCount = BitConverter.ToUInt16(data, imageOffset + 14);
                int compression = BitConverter.ToInt32(data, imageOffset + 16);
                if (bitCount != 32 || compression != 0)
                    throw new InvalidDataException("Only uncompressed 32-bit cursor bitmaps are supported.");
                if (headerSize < 40 || width <= 0 || height2 == 0 || (Math.Abs(height2) % 2) != 0)
                    throw new InvalidDataException("Invalid cursor bitmap header.");
                int height = Math.Abs(height2) / 2;
                long pixelStart = (long)imageOffset + headerSize;
                long pixelBytes = (long)width * height * 4;
                if (pixelStart + pixelBytes > (long)imageOffset + bytesInRes)
                    throw new InvalidDataException("Cursor bitmap pixels are out of range.");
                int p = (int)pixelStart;
                int n = width * height;
                for (int j = 0; j < n; j++, p += 4)
                {
                    int key = (result[p + 2] << 16) | (result[p + 1] << 8) | result[p];
                    int value;
                    if (map.TryGetValue(key, out value))
                    {
                        result[p] = (byte)(value & 0xFF);
                        result[p + 1] = (byte)((value >> 8) & 0xFF);
                        result[p + 2] = (byte)((value >> 16) & 0xFF);
                    }
                }
            }
            return result;
        }

        public static byte[] Ani(byte[] data, int[] fromRgb, int[] toRgb)
        {
            if (data == null || data.Length < 12) throw new InvalidDataException("ANI data is too short.");
            if (Encoding.ASCII.GetString(data, 0, 4) != "RIFF" || Encoding.ASCII.GetString(data, 8, 4) != "ACON")
                throw new InvalidDataException("Not an ACON animated cursor.");
            byte[] result = (byte[])data.Clone();
            int pos = 12;
            while (pos + 8 <= data.Length)
            {
                string id = Encoding.ASCII.GetString(data, pos, 4);
                int size = BitConverter.ToInt32(data, pos + 4);
                if (size < 0 || pos + 8 + size > data.Length)
                    throw new InvalidDataException("ANI chunk is out of range.");
                int body = pos + 8;
                if (id == "LIST" && size >= 4 && Encoding.ASCII.GetString(data, body, 4) == "fram")
                {
                    int p = body + 4;
                    int end = body + size;
                    while (p + 8 <= end)
                    {
                        string cid = Encoding.ASCII.GetString(data, p, 4);
                        int csize = BitConverter.ToInt32(data, p + 4);
                        if (csize < 0 || p + 8 + csize > end)
                            throw new InvalidDataException("ANI frame chunk is out of range.");
                        if (cid == "icon")
                        {
                            byte[] frame = new byte[csize];
                            Buffer.BlockCopy(data, p + 8, frame, 0, csize);
                            byte[] recolored = Cur(frame, fromRgb, toRgb);
                            Buffer.BlockCopy(recolored, 0, result, p + 8, csize);
                        }
                        p += 8 + csize + (csize & 1);
                    }
                }
                pos += 8 + size + (size & 1);
            }
            return result;
        }

        private static Dictionary<int, int> BuildMap(int[] fromRgb, int[] toRgb)
        {
            if (fromRgb == null || toRgb == null || fromRgb.Length != toRgb.Length)
                throw new ArgumentException("Palette source and target arrays must have equal length.");
            Dictionary<int, int> map = new Dictionary<int, int>();
            for (int i = 0; i < fromRgb.Length; i++) map[fromRgb[i]] = toRgb[i];
            return map;
        }
    }
}
