"""Generate the base-13 family. The parameter m=1 is the predicted point."""
import argparse


def fixed_point(m):
    if type(m) is not int or m < 1:
        raise ValueError('m must be a positive integer')
    return 'CBA98765' + '4' * m + '320CBA9' + '8' * m + '76543211'


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('m', type=int)
    print(fixed_point(parser.parse_args().m))
