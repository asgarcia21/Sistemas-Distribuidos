import numpy as np


def rot_x(x: float, y: float, z: float, theta: float) -> np.ndarray:
    '''
    Rota un punto en 3D alrededor del eje X por un ángulo dado.

    Parameters:
        x (float): coordenada en el eje X.
        y (float): coordenada en el eje Y.
        z (float): coordenada en el eje Z.
        theta (float): ángulo de rotación en radianes.

    Returns:
        np.ndarray: vector rotado en forma de arreglo numpy (3,).
    '''
    p = np.array([x, y, z])
    R = np.array([
        [1, 0, 0],
        [0, np.cos(theta), -np.sin(theta)],
        [0, np.sin(theta), np.cos(theta)]
    ])
    return R @ p


def rot_y(x: float, y: float, z: float, theta: float) -> np.ndarray:
    '''
    Rota un punto en 3D alrededor del eje Y por un ángulo dado.

    Parameters:
        x (float): coordenada en el eje X.
        y (float): coordenada en el eje Y.
        z (float): coordenada en el eje Z.
        theta (float): ángulo de rotación en radianes.

    Returns:
        np.ndarray: vector rotado en forma de arreglo numpy (3,).
    '''
    p = np.array([x, y, z])
    R = np.array([
        [np.cos(theta), 0, np.sin(theta)],
        [0, 1, 0],
        [-np.sin(theta), 0, np.cos(theta)]
    ])
    return R @ p


def rot_z(x: float, y: float, z: float, theta: float) -> np.ndarray:
    '''
    Rota un punto en 3D alrededor del eje Z por un ángulo dado.

    Parameters:
        x (float): coordenada en el eje X.
        y (float): coordenada en el eje Y.
        z (float): coordenada en el eje Z.
        theta (float): ángulo de rotación en radianes.

    Returns:
        np.ndarray: vector rotado en forma de arreglo numpy (3,).
    '''
    p = np.array([x, y, z])
    R = np.array([
        [np.cos(theta), -np.sin(theta), 0],
        [np.sin(theta), np.cos(theta), 0],
        [0, 0, 1]
    ])
    return R @ p


def rotar(x: float, y: float, z: float, theta: float, axis: str) -> np.ndarray:
    '''
    Rota un punto en 3D alrededor del eje especificado.

    Parameters:
        x (float): coordenada en el eje X.
        y (float): coordenada en el eje Y.
        z (float): coordenada en el eje Z.
        theta (float): ángulo de rotación en radianes.
        axis (str): eje de rotación; puede ser 'x', 'y' o 'z'.

    Returns:
        np.ndarray: vector rotado en forma de arreglo numpy (3,).

    Raises:
        ValueError: si el eje proporcionado no es 'x', 'y' o 'z'.
    '''
    if axis.lower() == 'x':
        return rot_x(x, y, z, theta)
    elif axis.lower() == 'y':
        return rot_y(x, y, z, theta)
    elif axis.lower() == 'z':
        return rot_z(x, y, z, theta)
    else:
        raise ValueError("El eje debe ser 'x', 'y' o 'z'.")
