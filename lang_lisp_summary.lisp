;; UNTESTED here (no SBCL). Run: sbcl --script summary.lisp data_pcsaft_numeric.csv
(defun split-commas (s)
  (loop with start = 0
        for pos = (position #\, s :start start)
        collect (subseq s start pos)
        while pos do (setf start (1+ pos))))
(defun num (s) (float (read-from-string s) 1d0))
(let* ((path (second sb-ext:*posix-argv*))
       (lines (with-open-file (in path)
                (loop for l = (read-line in nil) while l collect l)))
       (rows (remove-if (lambda (r) (null (first r)))
                        (mapcar #'split-commas (rest lines))))
       (n (length rows)))
  (format t "n=~a~%" n)
  (format t "mean_molarweight=~,3f~%" (/ (reduce #'+ (mapcar (lambda (r) (num (nth 0 r))) rows)) n))
  (format t "mean_epsilon_k=~,3f~%" (/ (reduce #'+ (mapcar (lambda (r) (num (nth 3 r))) rows)) n))
  (format t "association_fraction=~,3f~%"
          (/ (count "True" rows :key (lambda (r) (nth 4 r)) :test #'string=) n 1d0)))
