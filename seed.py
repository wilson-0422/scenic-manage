from app import create_app, db
from app.models.user import User
from app.models.merchant import Merchant
from app.models.equipment import Equipment, EquipmentSchedule
from app.models.ticket import Ticket
from app.models.event import Event
from app.models.complaint import Complaint
from datetime import date, time, timedelta
import random

app = create_app()

with app.app_context():
    db.create_all()

    if User.query.first():
        print("数据库已有数据，跳过种子数据初始化")
        exit(0)

    admin = User(username="admin", real_name="管理员", role="admin")
    admin.set_password("admin123")
    db.session.add(admin)

    staff1 = User(username="zhangwei", real_name="张伟", role="staff")
    staff1.set_password("123456")
    db.session.add(staff1)

    staff2 = User(username="lina", real_name="李娜", role="staff")
    staff2.set_password("123456")
    db.session.add(staff2)

    staff3 = User(username="wangfang", real_name="王芳", role="staff")
    staff3.set_password("123456")
    db.session.add(staff3)

    merchants_data = [
        {"name": "云顶餐厅", "category": "餐饮", "contact_person": "陈建国", "contact_phone": "13800138001", "location": "A区-山顶广场1号", "status": "运营中", "contract_start": date(2024, 1, 1), "contract_end": date(2025, 12, 31), "monthly_rent": 15000.00, "description": "山顶景观餐厅，主营川菜和粤菜"},
        {"name": "翠湖茶坊", "category": "餐饮", "contact_person": "刘秀英", "contact_phone": "13800138002", "location": "B区-翠湖畔3号", "status": "运营中", "contract_start": date(2024, 3, 1), "contract_end": date(2025, 6, 30), "monthly_rent": 8000.00, "description": "湖畔茶馆，提供各类名茶及茶点"},
        {"name": "山野风味馆", "category": "餐饮", "contact_person": "赵德明", "contact_phone": "13800138003", "location": "C区-民俗街5号", "status": "运营中", "contract_start": date(2024, 2, 15), "contract_end": date(2025, 8, 14), "monthly_rent": 10000.00, "description": "特色农家菜，以山珍野味为主"},
        {"name": "快乐冰淇淋屋", "category": "餐饮", "contact_person": "孙小美", "contact_phone": "13800138004", "location": "A区-儿童乐园旁", "status": "运营中", "contract_start": date(2024, 5, 1), "contract_end": date(2025, 10, 31), "monthly_rent": 5000.00, "description": "各类冰淇淋及冷饮"},
        {"name": "山水纪念品店", "category": "零售", "contact_person": "周丽华", "contact_phone": "13800138005", "location": "A区-入口广场2号", "status": "运营中", "contract_start": date(2024, 1, 1), "contract_end": date(2025, 12, 31), "monthly_rent": 12000.00, "description": "景区特色纪念品、手工艺品"},
        {"name": "竹韵工艺坊", "category": "零售", "contact_person": "吴明远", "contact_phone": "13800138006", "location": "C区-民俗街2号", "status": "运营中", "contract_start": date(2024, 4, 1), "contract_end": date(2025, 3, 31), "monthly_rent": 6000.00, "description": "竹编工艺品现场制作及销售"},
        {"name": "云雾特产超市", "category": "零售", "contact_person": "郑海涛", "contact_phone": "13800138007", "location": "A区-山顶广场3号", "status": "运营中", "contract_start": date(2024, 6, 1), "contract_end": date(2025, 5, 31), "monthly_rent": 9000.00, "description": "当地土特产、茶叶、药材"},
        {"name": "星空VR体验馆", "category": "娱乐", "contact_person": "钱学文", "contact_phone": "13800138008", "location": "B区-科技馆1号", "status": "运营中", "contract_start": date(2024, 3, 1), "contract_end": date(2025, 8, 31), "monthly_rent": 18000.00, "description": "VR沉浸式体验，含飞行、潜水等主题"},
        {"name": "丛林探险营", "category": "娱乐", "contact_person": "冯志强", "contact_phone": "13800138009", "location": "D区-密林区", "status": "运营中", "contract_start": date(2024, 2, 1), "contract_end": date(2025, 7, 31), "monthly_rent": 20000.00, "description": "户外拓展训练、丛林穿越"},
        {"name": "湖畔摄影馆", "category": "服务", "contact_person": "黄晓燕", "contact_phone": "13800138010", "location": "B区-翠湖畔1号", "status": "运营中", "contract_start": date(2024, 1, 15), "contract_end": date(2025, 12, 14), "monthly_rent": 7000.00, "description": "景区旅拍、古装写真"},
        {"name": "游客医疗站", "category": "服务", "contact_person": "杨医生", "contact_phone": "13800138011", "location": "A区-服务中心旁", "status": "运营中", "contract_start": date(2024, 1, 1), "contract_end": date(2025, 12, 31), "monthly_rent": 3000.00, "description": "基础医疗服务、急救处理"},
        {"name": "老街豆腐坊", "category": "餐饮", "contact_person": "马大娘", "contact_phone": "13800138012", "location": "C区-民俗街8号", "status": "已停业", "contract_start": date(2023, 6, 1), "contract_end": date(2024, 5, 31), "monthly_rent": 4500.00, "description": "传统手工豆腐制作体验"},
        {"name": "云端书吧", "category": "服务", "contact_person": "林小雨", "contact_phone": "13800138013", "location": "A区-山顶广场5号", "status": "装修中", "contract_start": date(2024, 9, 1), "contract_end": date(2026, 8, 31), "monthly_rent": 8500.00, "description": "山顶阅读空间，预计下月开业"},
    ]
    for m in merchants_data:
        db.session.add(Merchant(**m))

    equipment_data = [
        {"name": "云端飞龙过山车", "equipment_type": "过山车", "location": "A区-山顶西侧", "capacity": 24, "status": "正常", "daily_check": "已检", "last_maintenance": date(2024, 11, 15), "description": "全长1200米，最高点48米"},
        {"name": "梦幻旋转木马", "equipment_type": "旋转类", "location": "A区-儿童乐园", "capacity": 36, "status": "正常", "daily_check": "已检", "last_maintenance": date(2024, 10, 20), "description": "双层旋转木马"},
        {"name": "激流勇进", "equipment_type": "水上项目", "location": "B区-翠湖东侧", "capacity": 20, "status": "正常", "daily_check": "已检", "last_maintenance": date(2024, 11, 1), "description": "落差15米水上项目"},
        {"name": "天空之眼摩天轮", "equipment_type": "观景设施", "location": "A区-山顶广场", "capacity": 160, "status": "正常", "daily_check": "已检", "last_maintenance": date(2024, 9, 10), "description": "高度88米，可俯瞰全景区"},
        {"name": "海盗船", "equipment_type": "旋转类", "location": "A区-冒险湾", "capacity": 40, "status": "正常", "daily_check": "未检", "last_maintenance": date(2024, 8, 25), "description": "大型摆锤类设备"},
        {"name": "峡谷漂流", "equipment_type": "水上项目", "location": "D区-峡谷入口", "capacity": 8, "status": "维护中", "daily_check": "未检", "last_maintenance": date(2024, 11, 20), "description": "人工漂流河道，当前维护中"},
        {"name": "碰碰车", "equipment_type": "娱乐设施", "location": "A区-儿童乐园", "capacity": 20, "status": "正常", "daily_check": "已检", "last_maintenance": date(2024, 10, 5), "description": "电动碰碰车"},
        {"name": "高空蹦极", "equipment_type": "极限项目", "location": "D区-悬崖区", "capacity": 1, "status": "停用", "daily_check": "未检", "last_maintenance": date(2024, 7, 1), "description": "55米高空蹦极，季节性开放"},
    ]
    for e in equipment_data:
        db.session.add(Equipment(**e))

    db.session.flush()

    today = date.today()
    operators = ["张伟", "李娜", "王芳", "刘强", "陈明", "赵磊", "孙丽", "周杰"]
    for eq in Equipment.query.all():
        for day_offset in range(-2, 5):
            sched_date = today + timedelta(days=day_offset)
            if day_offset < 0:
                sched_status = "已完成"
            elif day_offset == 0:
                sched_status = "执行中"
            else:
                sched_status = "待执行"
            db.session.add(EquipmentSchedule(
                equipment_id=eq.id,
                schedule_date=sched_date,
                start_time=time(9, 0),
                end_time=time(17, 0),
                operator=random.choice(operators),
                status=sched_status,
                remarks="",
            ))

    ticket_types = ["成人票", "儿童票", "老人票", "团体票", "年卡"]
    categories = ["平日", "周末", "节假日"]
    channels = ["窗口", "线上", "旅行社", "合作方"]
    prices = {"成人票": 168, "儿童票": 88, "老人票": 68, "团体票": 128, "年卡": 688}

    for day_offset in range(30):
        sale_date = today - timedelta(days=day_offset)
        for tt in ticket_types:
            cat = random.choice(categories)
            ch = random.choice(channels)
            qty = random.randint(100, 500)
            sold = random.randint(50, qty)
            db.session.add(Ticket(
                ticket_type=tt,
                category=cat,
                price=prices[tt],
                quantity=qty,
                sold=sold,
                sale_date=sale_date,
                channel=ch,
            ))

    events_data = [
        {"name": "新春灯会", "event_type": "节庆", "location": "全景区", "start_date": date(2025, 1, 25), "end_date": date(2025, 2, 15), "budget": 500000, "actual_cost": 480000, "status": "已结束", "responsible_person": "张伟", "description": "春节大型灯会活动，含花灯展览、民俗表演、猜灯谜等"},
        {"name": "樱花文化节", "event_type": "文化", "location": "B区-樱花大道", "start_date": date(2025, 3, 15), "end_date": date(2025, 4, 15), "budget": 200000, "actual_cost": 185000, "status": "已结束", "responsible_person": "李娜", "description": "樱花季赏花活动，含摄影比赛、汉服体验"},
        {"name": "端午龙舟赛", "event_type": "节庆", "location": "B区-翠湖", "start_date": date(2025, 5, 31), "end_date": date(2025, 6, 2), "budget": 150000, "actual_cost": 0, "status": "筹备中", "responsible_person": "王芳", "description": "端午节龙舟竞渡及包粽子体验"},
        {"name": "山水实景演出", "event_type": "演艺", "location": "D区-峡谷剧场", "start_date": date(2025, 4, 1), "end_date": date(2025, 10, 31), "budget": 800000, "actual_cost": 350000, "status": "进行中", "responsible_person": "张伟", "description": "大型山水实景演出，每晚8点开演"},
        {"name": "暑期亲子嘉年华", "event_type": "促销", "location": "A区-儿童乐园", "start_date": date(2025, 7, 1), "end_date": date(2025, 8, 31), "budget": 300000, "actual_cost": 0, "status": "筹备中", "responsible_person": "李娜", "description": "暑期亲子互动活动，含游乐优惠、亲子DIY"},
        {"name": "中秋赏月晚会", "event_type": "节庆", "location": "A区-山顶广场", "start_date": date(2025, 9, 14), "end_date": date(2025, 9, 15), "budget": 120000, "actual_cost": 0, "status": "筹备中", "responsible_person": "王芳", "description": "中秋赏月、文艺演出、月饼品鉴"},
        {"name": "国庆黄金周促销", "event_type": "促销", "location": "全景区", "start_date": date(2025, 10, 1), "end_date": date(2025, 10, 7), "budget": 250000, "actual_cost": 0, "status": "筹备中", "responsible_person": "张伟", "description": "国庆期间门票优惠、消费满减活动"},
    ]
    for e in events_data:
        db.session.add(Event(**e))

    complaints_data = [
        {"complainant": "张先生", "contact_phone": "13900139001", "complaint_type": "服务态度", "content": "在云顶餐厅用餐时，服务员态度恶劣，上菜速度极慢，等了将近一个小时才上齐菜。多次催促无果，严重影响用餐体验。", "location": "A区-山顶广场1号", "status": "已处理", "handler": "张伟", "result": "已向游客道歉并免除餐费，对涉事服务员进行培训处理"},
        {"complainant": "李女士", "contact_phone": "13900139002", "complaint_type": "设施问题", "content": "梦幻旋转木马在运行过程中出现异常响声，工作人员未及时处理，存在安全隐患。", "location": "A区-儿童乐园", "status": "已处理", "handler": "李娜", "result": "已安排维修人员检查，确认为轴承润滑不足，已完成维修并加强日常巡检"},
        {"complainant": "王先生", "contact_phone": "13900139003", "complaint_type": "环境卫生", "content": "翠湖边垃圾桶数量不足，垃圾堆积严重，湖面有漂浮物，影响景观和游玩体验。", "location": "B区-翠湖畔", "status": "处理中", "handler": "王芳", "result": ""},
        {"complainant": "赵女士", "contact_phone": "13900139004", "complaint_type": "价格争议", "content": "景区内矿泉水售价8元一瓶，明显高于市场价格，认为存在价格欺诈行为。", "location": "A区-山顶广场", "status": "待处理", "handler": "", "result": ""},
        {"complainant": "陈先生", "contact_phone": "13900139005", "complaint_type": "安全隐患", "content": "峡谷漂流项目安全带老化，部分卡扣无法正常锁紧，存在严重安全风险。", "location": "D区-峡谷入口", "status": "已处理", "handler": "张伟", "result": "已立即停运设备，更换全部安全带，经检测合格后恢复运营"},
        {"complainant": "刘女士", "contact_phone": "13900139006", "complaint_type": "服务态度", "content": "在山水纪念品店购买商品后要求开具发票，店员以各种理由推脱，态度极差。", "location": "A区-入口广场2号", "status": "处理中", "handler": "李娜", "result": ""},
        {"complainant": "孙先生", "contact_phone": "13900139007", "complaint_type": "环境卫生", "content": "民俗街公共厕所卫生条件差，异味严重，洗手设施损坏，地面湿滑。", "location": "C区-民俗街", "status": "待处理", "handler": "", "result": ""},
        {"complainant": "周女士", "contact_phone": "13900139008", "complaint_type": "设施问题", "content": "天空之眼摩天轮排队时间超过2小时，且无遮阳设施，老人和儿童在烈日下排队非常辛苦。", "location": "A区-山顶广场", "status": "待处理", "handler": "", "result": ""},
        {"complainant": "吴先生", "contact_phone": "13900139009", "complaint_type": "其他", "content": "景区内手机信号极差，无法正常通话和上网，紧急情况下无法联系工作人员。", "location": "全景区", "status": "处理中", "handler": "王芳", "result": ""},
        {"complainant": "郑女士", "contact_phone": "13900139010", "complaint_type": "安全隐患", "content": "密林区步道护栏松动，部分木板腐朽，雨天路滑极易发生坠落事故。", "location": "D区-密林区", "status": "待处理", "handler": "", "result": ""},
    ]
    for c in complaints_data:
        db.session.add(Complaint(**c))

    db.session.commit()
    print("种子数据初始化完成！")
    print("管理员账号: admin / admin123")
    print("普通账号: zhangwei / 123456, lina / 123456, wangfang / 123456")
