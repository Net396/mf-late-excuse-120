"""Entry for make.fun bounty: u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010."""
import os
TEXT='My cat sat on my alarm, snoozed it with her whole body, and looked so proud I had to applaud before leaving.'
def main():
    assert 1<=len(TEXT)<=120
    out=os.environ.get("OUTPUT_DIR","/output")
    os.makedirs(out,exist_ok=True)
    open(os.path.join(out,"entry.txt"),"w",encoding="utf-8").write(TEXT)
if __name__=="__main__": main()
