
import pyautogui
import time

def move_mouse(x, y, duration=0.5):
    """
    控制鼠标移动到指定坐标
    
    参数:
    x: 目标位置的x坐标
    y: 目标位置的y坐标
    duration: 移动所需的时间（秒），默认为0.5秒
    """
    pyautogui.moveTo(x, y, duration=duration)

def move_mouse_relative(dx, dy, duration=0.5):
    """
    相对当前位置移动鼠标
    
    参数:
    dx: x轴方向的移动距离（像素）
    dy: y轴方向的移动距离（像素）
    duration: 移动所需的时间（秒），默认为0.5秒
    """
    pyautogui.moveRel(dx, dy, duration=duration)

def get_mouse_position():
    """
    获取当前鼠标位置
    
    返回:
    (x, y): 当前鼠标的坐标
    """
    return pyautogui.position()

def click_at_position(x, y, click_type='left', clicks=1, interval=0.0, duration=0.5):
    """
    在指定位置点击鼠标
    
    参数:
    x: 点击位置的x坐标
    y: 点击位置的y坐标
    click_type: 点击类型，'left'表示左键，'right'表示右键，默认为'left'
    clicks: 点击次数，默认为1次
    interval: 多次点击之间的间隔时间（秒），默认为0.0
    duration: 移动到指定位置所需的时间
    """
    pyautogui.moveTo(x, y, duration=duration)
    if click_type == 'left':
        pyautogui.click(clicks=clicks, interval=interval)
    elif click_type == 'right':
        pyautogui.rightClick(clicks=clicks, interval=interval)

def drag_mouse(x, y, duration=1):
    """
    拖拽鼠标到指定位置
    
    参数:
    x: 拖拽终点的x坐标
    y: 拖拽终点的y坐标
    duration: 拖拽持续时间（秒）
    """
    pyautogui.dragTo(x, y, duration=duration)

def scroll_mouse(x, y, clicks, duration=0.5):
    """
    在指定位置滚动鼠标
    
    参数:
    x: 滚动位置的x坐标
    y: 滚动位置的y坐标
    clicks: 滚动量，正数向上滚动，负数向下滚动
    duration: 移动到指定位置所需的时间
    """
    pyautogui.moveTo(x, y, duration=duration)
    pyautogui.scroll(clicks)

def main():
    """
    主函数，从终端输入坐标控制鼠标移动和点击
    """
    print("鼠标控制程序")
    print("屏幕分辨率:", pyautogui.size())
    print("当前鼠标位置:", get_mouse_position())
    print("\n移动和点击命令格式:")
    print("- 移动鼠标: 'x,y' (例如: 500,300)")
    print("- 相对移动: 'rel,dx,dy' (例如: rel,100,50)")
    print("- 左键单击: 'left,x,y' (例如: left,500,300)")
    print("- 左键双击: 'double_left,x,y' (例如: double_left,500,300)")
    print("- 右键单击: 'right,x,y' (例如: right,500,300)")
    print("- 右键双击: 'double_right,x,y' (例如: double_right,500,300)")
    print("- 滚动鼠标: 'scroll,x,y,amount' (例如: scroll,500,300,3)")
    print("- 查看位置: 'current'")
    print("- 退出程序: 'quit'")
    
    while True:
        try:
            user_input = input("\n请输入命令: ").strip()
            
            if user_input.lower() == 'quit':
                print("程序退出")
                break
            elif user_input.lower() == 'current':
                pos = get_mouse_position()
                print(f"当前鼠标位置: ({pos.x}, {pos.y})")
                continue
            
            parts = user_input.split(',')
            
            if len(parts) == 2:  # 标准坐标输入 x,y
                x = int(parts[0])
                y = int(parts[1])
                print(f"移动鼠标到坐标: ({x}, {y})")
                move_mouse(x, y)
            elif len(parts) == 3 and parts[0].lower() == 'rel':  # 相对移动 rel,dx,dy
                dx = int(parts[1])
                dy = int(parts[2])
                print(f"相对移动鼠标: ({dx}, {dy})")
                move_mouse_relative(dx, dy)
            elif len(parts) == 3 and parts[0].lower() == 'left':  # 左键单击
                x = int(parts[1])
                y = int(parts[2])
                print(f"在坐标 ({x}, {y}) 处左键单击")
                click_at_position(x, y, 'left', 1)
            elif len(parts) == 3 and parts[0].lower() == 'double_left':  # 左键双击
                x = int(parts[1])
                y = int(parts[2])
                print(f"在坐标 ({x}, {y}) 处左键双击")
                click_at_position(x, y, 'left', 2, 0.2)
            elif len(parts) == 3 and parts[0].lower() == 'right':  # 右键单击
                x = int(parts[1])
                y = int(parts[2])
                print(f"在坐标 ({x}, {y}) 处右键单击")
                click_at_position(x, y, 'right', 1)
            elif len(parts) == 3 and parts[0].lower() == 'double_right':  # 右键双击
                x = int(parts[1])
                y = int(parts[2])
                print(f"在坐标 ({x}, {y}) 处右键双击")
                click_at_position(x, y, 'right', 2, 0.2)
            elif len(parts) == 4 and parts[0].lower() == 'scroll':  # 滚动
                x = int(parts[1])
                y = int(parts[2])
                amount = int(parts[3])
                print(f"在坐标 ({x}, {y}) 处滚动 {amount}")
                scroll_mouse(x, y, amount)
            else:
                print("输入格式错误，请参考以下格式:")
                print("- 移动: 'x,y' (例如: 500,300)")
                print("- 相对移动: 'rel,dx,dy' (例如: rel,100,50)")
                print("- 左键单击: 'left,x,y' (例如: left,500,300)")
                print("- 左键双击: 'double_left,x,y' (例如: double_left,500,300)")
                print("- 右键单击: 'right,x,y' (例如: right,500,300)")
                print("- 右键双击: 'double_right,x,y' (例如: double_right,500,300)")
                print("- 滚动: 'scroll,x,y,amount' (例如: scroll,500,300,3)")
                print("- 查看位置: 'current'")
                print("- 退出: 'quit'")
                
        except ValueError:
            print("输入值错误，请确保输入的坐标和参数是数字")
        except Exception as e:
            print(f"发生错误: {e}")

if __name__ == "__main__":
    main()