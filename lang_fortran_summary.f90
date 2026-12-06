! UNTESTED here (no gfortran). Build: gfortran -O2 summary.f90 -o summary
! Usage: ./summary data_pcsaft_numeric.csv
program summary
  implicit none
  character(len=512) :: path, header
  character(len=8) :: flag
  real(8) :: mw, m, sg, eps, sum_mw, sum_eps
  integer :: u, n, a, ios
  call get_command_argument(1, path)
  open(newunit=u, file=trim(path), status='old', action='read')
  read(u, '(A)') header
  n = 0; a = 0; sum_mw = 0d0; sum_eps = 0d0
  do
    read(u, *, iostat=ios) mw, m, sg, eps, flag
    if (ios /= 0) exit
    sum_mw = sum_mw + mw
    sum_eps = sum_eps + eps
    if (trim(flag) == 'True') a = a + 1
    n = n + 1
  end do
  close(u)
  write(*, '(A,I0)') 'n=', n
  write(*, '(A,F0.3)') 'mean_molarweight=', sum_mw / n
  write(*, '(A,F0.3)') 'mean_epsilon_k=', sum_eps / n
  write(*, '(A,F0.3)') 'association_fraction=', real(a, 8) / n
end program summary
