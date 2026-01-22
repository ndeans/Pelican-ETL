import base64
import hashlib

def create_sample_enex():
    # Create a tiny 1x1 PNG image
    # 1x1 red pixel
    img_data = base64.b64decode("iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mP8z8BQDwAEhQGAhKmMIQAAAABJRU5ErkJggg==")
    img_b64 = base64.b64encode(img_data).decode("ascii")
    img_hash = hashlib.md5(img_data).hexdigest()
    
    enex_content = f"""<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE en-export SYSTEM "http://xml.evernote.com/pub/evernote-export3.dtd">
<en-export export-date="20231026T000000Z" application="Evernote" version="10.60.4">
  <note>
    <title>Test Note with Attachment</title>
    <content>
      <![CDATA[<?xml version="1.0" encoding="UTF-8" standalone="no"?>
      <!DOCTYPE en-note SYSTEM "http://xml.evernote.com/pub/enml2.dtd">
      <en-note>
        <div>Here is an image:</div>
        <en-media hash="{img_hash}" type="image/png" />
        <div>End of note.</div>
      </en-note>]]>
    </content>
    <created>20231026T000000Z</created>
    <updated>20231026T000000Z</updated>
    <resource>
      <data encoding="base64">
        {img_b64}
      </data>
      <mime>image/png</mime>
      <resource-attributes>
        <file-name>test_image.png</file-name>
      </resource-attributes>
    </resource>
  </note>
</en-export>
"""
    with open("sample_with_attachment.enex", "w") as f:
        f.write(enex_content)
    print(f"Created sample_with_attachment.enex with image hash: {img_hash}")

if __name__ == "__main__":
    create_sample_enex()
