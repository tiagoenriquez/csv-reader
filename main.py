import sys
from src.views.frames.delimiter_selector_frame import DelimiterSelectionFrame
from src.views.frames.file_selection_frame import FileSelectionFrame
from src.views.frames.my_frame import MyFrame


if len(sys.argv) == 1:
    FileSelectionFrame(MyFrame())
else:
    DelimiterSelectionFrame(MyFrame(), sys.argv[1])
