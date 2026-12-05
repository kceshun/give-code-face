Pseudocode
```
START

    INPUT Mathematics score
    INPUT Computing score
    INPUT FDE score

    IF Mathematics score < 0 OR Mathematics score > 100
       OR Computing score < 0 OR Computing score > 100
       OR FDE score < 0 OR FDE score > 100 THEN

        DISPLAY "Invalid score. Scores must be between 0 and 100."

    ELSE
 // Determine Mathematics grade
        IF Mathematics score >= 80 THEN
            DISPLAY "Mathematics: A - Pass"
        ELSE IF Mathematics score >= 70 THEN
            DISPLAY "Mathematics: B - Pass"
        ELSE IF Mathematics score >= 60 THEN
            DISPLAY "Mathematics: C - Pass"
        ELSE IF Mathematics score >= 50 THEN
            DISPLAY "Mathematics: D - Pass"
        ELSE
            DISPLAY "Mathematics: F - Fail"
        ENDIF

        // Determine Computing grade
        IF Computing score >= 80 THEN
            DISPLAY "Computing: A - Pass"
        ELSE IF Computing score >= 70 THEN
            DISPLAY "Computing: B - Pass"
        ELSE IF Computing score >= 60 THEN
            DISPLAY "Computing: C - Pass"
        ELSE IF Computing score >= 50 THEN
            DISPLAY "Computing: D - Pass"
        ELSE
            DISPLAY "Computing: F - Fail"
        ENDIF

        // Determine FDE grade
        IF FDE score >= 80 THEN
            DISPLAY "FDE: A - Pass"
            ELSE IF FDE score >= 70 THEN
            DISPLAY "FDE: B - Pass"
        ELSE IF FDE score >= 60 THEN
            DISPLAY "FDE: C - Pass"
        ELSE IF FDE score >= 50 THEN
            DISPLAY "FDE: D - Pass"
        ELSE
            DISPLAY "FDE: F - Fail"
        ENDIF

        // Calculate average score
        SET Average = (Mathematics score + Computing score + FDE score) / 3

        DISPLAY "Average score:", Average

        // Determine overall verdict
        IF Mathematics score >= 50 AND Computing score >= 50
           AND FDE score >= 50 THEN

            DISPLAY "Overall verdict: Pass"

        ELSE
            DISPLAY "Overall verdict: Fail"
        ENDIF

    ENDIF

STOP
```
