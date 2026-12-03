       DRONE VIDEO + TELEMETRY
                 |
                 v
          VIDEO PROCESSING
          (OpenCV / Python)
                 |
                 v
          FRAME EXTRACTION
                 |
          +------+------+
          |             |
          v             v
    YOLO OBJECT      BLIP IMAGE
     DETECTION       CAPTIONING
          |             |
          +------+------+
                 |
                 v
        DETECTION + CAPTIONS
          + TELEMETRY
                 |
                 v
          SQLITE DATABASE
          (Frame Indexing)
                 |
          +------+------+
          |             |
          v             v
     SECURITY ALERTS   CONTEXT
       (Rule-based)    SUMMARY
          |             |
          +------+------+
                 |
                 v
        STREAMLIT DASHBOARD
                 |
                 v
          USER QUERY / SEARCH