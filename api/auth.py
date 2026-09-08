from datetime import datetime, timedelta, timezone

from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from jose import JWTError, jwt
from passlib.context import CryptContext

from models.users import get_user_by_username


# =========================================================
# إعدادات JWT
# =========================================================
# تحذير مهم: هذا مفتاح تجريبي للدراسة فقط. قبل النشر الفعلي على
# الإنترنت لاحقًا، يجب استبداله بمفتاح عشوائي طويل وحفظه كمتغير
# بيئة (Environment Variable)، وليس مكتوبًا مباشرة في الكود -
# سنتعامل مع هذا التفصيل تحديدًا في مرحلة النشر القادمة.
SECRET_KEY = "CHANGE_THIS_TO_A_LONG_RANDOM_SECRET_BEFORE_DEPLOYMENT"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 60


router = APIRouter(tags=["Auth"])

# يتولى تشفير وفحص كلمات المرور عبر bcrypt.
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# يخبر FastAPI أن "الحصول على Token" يتم عبر POST /login تحديدًا.
# هذا ما يُنتج شكل "Authorize" التفاعلي في /docs لاحقًا.
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")


def hash_password(password: str) -> str:
    """تُستخدم عند إنشاء مستخدم جديد فقط (راجعي create_admin.py)."""

    return pwd_context.hash(password)


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """تقارن كلمة مرور نصية بالبصمة المخزنة، دون فك تشفيرها إطلاقًا
    (bcrypt غير قابلة للعكس أصلًا - هذه خاصيتها الأمنية الأساسية).
    """

    return pwd_context.verify(plain_password, hashed_password)


def create_access_token(data: dict) -> str:
    """تُنشئ Token موقّعًا يحمل البيانات المُمرَّرة + وقت انتهاء
    صلاحية. "sub" (subject) هو الاصطلاح القياسي لتخزين هوية صاحب
    الرمز - هنا اسم المستخدم.
    """

    to_encode = data.copy()
    expire = datetime.now(timezone.utc) + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire})

    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)


@router.post("/login")
def login(form_data: OAuth2PasswordRequestForm = Depends()):
    """نقطة تسجيل الدخول الوحيدة. لاحظي: OAuth2PasswordRequestForm
    يفرض إرسال البيانات كـ Form وليس JSON - هذا معيار قياسي لهذا
    النوع تحديدًا من نقاط الاتصال، ستلاحظينه في /docs كحقول عادية
    وليس صندوق JSON كالمعتاد.
    """

    user = get_user_by_username(form_data.username)

    if user is None or not verify_password(form_data.password, user[2]):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"}
        )

    access_token = create_access_token(data={"sub": user[1]})

    return {"access_token": access_token, "token_type": "bearer"}


def get_current_user(token: str = Depends(oauth2_scheme)) -> str:
    """Dependency الحماية الرئيسية. تُضاف كمعامل لأي نقطة اتصال
    تريدين حمايتها، مثل:

        def delete_something(item_id: int, current_user: str = Depends(get_current_user)):
            ...

    إن لم يُرسَل Token صالح، تتوقف FastAPI هنا تلقائيًا بخطأ 401،
    ولا تُنفَّذ دالة نقطة الاتصال إطلاقًا.
    """

    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"}
    )

    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username = payload.get("sub")

        if username is None:
            raise credentials_exception

    except JWTError:
        raise credentials_exception

    user = get_user_by_username(username)

    if user is None:
        raise credentials_exception

    return username
