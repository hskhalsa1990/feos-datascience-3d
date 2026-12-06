      * UNTESTED here (no COBOL compiler). Build: cobc -x summary.cob
      * Run: ./summary data_pcsaft_numeric.csv  (file name passed via env FEOS_CSV)
       IDENTIFICATION DIVISION.
       PROGRAM-ID. SUMMARY.
       ENVIRONMENT DIVISION.
       INPUT-OUTPUT SECTION.
       FILE-CONTROL.
           SELECT F ASSIGN TO DYNAMIC WS-PATH ORGANIZATION LINE SEQUENTIAL.
       DATA DIVISION.
       FILE SECTION.
       FD F.
       01 REC PIC X(200).
       WORKING-STORAGE SECTION.
       01 WS-PATH PIC X(200).
       01 WS-EOF PIC X VALUE 'N'.
       01 WS-HDR PIC X VALUE 'Y'.
       01 MW-S PIC X(30). 01 M-S PIC X(30). 01 SG-S PIC X(30).
       01 EPS-S PIC X(30). 01 FLAG PIC X(10).
       01 N PIC 9(6) VALUE 0.
       01 A PIC 9(6) VALUE 0.
       01 SUM-MW PIC S9(12)V9(6) VALUE 0.
       01 SUM-EPS PIC S9(12)V9(6) VALUE 0.
       01 AVG PIC S9(12)V9(6).
       PROCEDURE DIVISION.
       MAIN.
           ACCEPT WS-PATH FROM ENVIRONMENT "FEOS_CSV"
           OPEN INPUT F
           PERFORM UNTIL WS-EOF = 'Y'
               READ F AT END MOVE 'Y' TO WS-EOF
                   NOT AT END
                       IF WS-HDR = 'Y' MOVE 'N' TO WS-HDR
                       ELSE
                           UNSTRING REC DELIMITED BY ','
                               INTO MW-S M-S SG-S EPS-S FLAG
                           ADD 1 TO N
                           ADD FUNCTION NUMVAL(MW-S) TO SUM-MW
                           ADD FUNCTION NUMVAL(EPS-S) TO SUM-EPS
                           IF FUNCTION TRIM(FLAG) = "True" ADD 1 TO A END-IF
                       END-IF
               END-READ
           END-PERFORM
           CLOSE F
           DISPLAY "n=" N
           COMPUTE AVG = SUM-MW / N
           DISPLAY "mean_molarweight=" AVG
           COMPUTE AVG = SUM-EPS / N
           DISPLAY "mean_epsilon_k=" AVG
           COMPUTE AVG = A / N
           DISPLAY "association_fraction=" AVG
           STOP RUN.
