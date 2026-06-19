import math

def solve_projection(W_target, H_target, r, D_val, L_val, p_val, N_x, N_y, fit_mode, 
                     lock_D, lock_L, lock_p, source='input', w_val=None):
    D = D_val
    L = L_val
    p_target = p_val / 100.0
    
    if lock_p:
        p_x = p_target
        p_y = p_target
    else:
        p_target = 0.30  # Search default
        
    if source == 'output' and w_val is not None:
        w = w_val
    else:
        if lock_D and lock_L:
            w = D / L
        else:
            if N_x is None or N_y is None:
                N_y_calc = 1 if N_y is None else N_y
                h_base = H_target / (1 + (N_y_calc - 1) * (1 - p_target))
                w_base = h_base * r
                N_x_calc = max(1, math.ceil(1 + (W_target / w_base - 1) / (1 - p_target)))
                N_x = N_x_calc
                N_y = N_y_calc
                
            w_W = W_target / (1 + (N_x - 1) * (1 - p_target))
            w_H = (H_target * r) / (1 + (N_y - 1) * (1 - p_target))
            
            if fit_mode == 'Cover':
                w = max(w_W, w_H)
            elif fit_mode == 'Fit Width':
                w = w_W
            else:
                w = w_H
                
    h = w / r
    
    if lock_p:
        p_x = p_target
        p_y = p_target
    else:
        if N_x > 1:
            p_limit_x = 1 - (W_target / w - 1) / (N_x - 1)
            p_x = max(0.05, min(0.45, p_limit_x))
        else:
            p_x = 0.05
            
        if N_y > 1:
            p_limit_y = 1 - (H_target / h - 1) / (N_y - 1)
            p_y = max(0.05, min(0.45, p_limit_y))
        else:
            p_y = 0.05
            
    W_covered = w * (1 + (N_x - 1) * (1 - p_x))
    H_covered = h * (1 + (N_y - 1) * (1 - p_y))
    
    TOLERANCE = 0.01
    if W_covered < W_target - TOLERANCE or H_covered < H_target - TOLERANCE:
        raise ValueError("Cannot cover the target screen with these parameters.")
        
    if not lock_p:
        if (N_x > 1 and not (0.05 - TOLERANCE <= p_x <= 0.45 + TOLERANCE)) or \
           (N_y > 1 and not (0.05 - TOLERANCE <= p_y <= 0.45 + TOLERANCE)):
            raise ValueError("Overlap ratio is outside the allowable range of 5% - 45%.")
            
    if lock_D and lock_L:
        pass
    elif lock_D:
        L = D / w
    elif lock_L:
        D = L * w
    else:
        if source == 'output':
            D = L * w
        else:
            L = D / w
            
    if w <= 0 or h <= 0 or D <= 0 or L <= 0:
        raise ValueError("Invalid positive dimensions calculated.")
        
    return {
        'N_x': N_x,
        'N_y': N_y,
        'w': w,
        'h': h,
        'D': D,
        'L': L,
        'p_x': p_x,
        'p_y': p_y,
        'W_covered': W_covered,
        'H_covered': H_covered
    }

if __name__ == '__main__':
    # Test Case 1: Default Forward (No locks)
    print("Test 1: Default Forward (No locks)")
    try:
        res1 = solve_projection(18000, 6000, 16/9, 20000, 1.875, 30.0, None, 1, 'Cover', False, False, False)
        print(f"  Success: N_x={res1['N_x']}, w={res1['w']:.2f}, overlap={res1['p_x']*100:.2f}%, D={res1['D']:.2f}")
    except ValueError as e:
        print(f"  Failed: {e}")

    # Test Case 2: Locked D & Locked L (w is fixed to D/L = 20000/1.875 = 10666.67)
    print("\nTest 2: Locked D & Locked L (w fixed)")
    try:
        res2 = solve_projection(18000, 6000, 16/9, 20000, 1.875, 30.0, 2, 1, 'Cover', True, True, False)
        print(f"  Success: N_x={res2['N_x']}, w={res2['w']:.2f}, overlap={res2['p_x']*100:.2f}%, D={res2['D']:.2f}")
    except ValueError as e:
        print(f"  Failed: {e}")

    # Test Case 3: Locked D, Locked L, and Locked Overlap to 40% (should fail because w is fixed and 40% overlap covers only 10666.67 * 1.6 = 17066.67 < 18000)
    print("\nTest 3: Locked D, L, and p=40% (Should fail)")
    try:
        res3 = solve_projection(18000, 6000, 16/9, 20000, 1.875, 40.0, 2, 1, 'Cover', True, True, True)
        print(f"  Success: N_x={res3['N_x']}, w={res3['w']:.2f}, overlap={res3['p_x']*100:.2f}%, D={res3['D']:.2f}")
    except ValueError as e:
        print(f"  Failed: {e}")

    # Test Case 4: Locked Overlap to 20% (w should adapt, D will change since L is not locked, or D is locked so L adapts)
    print("\nTest 4: Locked p=20%, Locked D (L adapts)")
    try:
        res4 = solve_projection(18000, 6000, 16/9, 20000, 1.875, 20.0, 2, 1, 'Cover', True, False, True)
        print(f"  Success: N_x={res4['N_x']}, w={res4['w']:.2f}, L={res4['L']:.4f}, overlap={res4['p_x']*100:.2f}%, D={res4['D']:.2f}")
    except ValueError as e:
        print(f"  Failed: {e}")
