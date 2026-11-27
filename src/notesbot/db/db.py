from sqlalchemy import select, case
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine, async_sessionmaker
from notesbot.db.models import Users, Note, Priority
from notesbot.errors import UserNotFound, UserExists
from notesbot.db.models import Base


class DataBaseApi():
    def __init__(self, url):
        self.url = url
        self.session: AsyncSession | None = None

    async def init_db(self):
        self.engine = create_async_engine(url=self.url, echo=True)
        self.sessionlocal = async_sessionmaker(self.engine, expire_on_commit=False)

        async with self.engine.begin() as conn:
            await conn.run_sync(Base.metadata.create_all)

    async def __aenter__(self):
        await self.init_db()
        self.session = self.sessionlocal()

        return self

    async def __aexit__(self, exc_type, exc, tb):
        if self.session:
            await self.session.close()

    async def get_by_id(self, telegram_id: int) -> Users | None:
        user = await self.session.scalar(select(Users).where(Users.telegram_id == telegram_id))
        if not user:
            return None
        return user


    async def create_user(self, telegram_id: int) -> Users:
        user = await self.get_by_id(telegram_id=telegram_id)
        if user:
            raise UserExists
        new_user = Users(telegram_id=telegram_id)
        try:
            self.session.add(new_user)
        except Exception as error:
            raise error
        await self.session.commit()
        return new_user


    async def add_note(self, telegram_id: int, name: str, text: str, priority: Priority) -> Note:
        user = await self.get_by_id(telegram_id=telegram_id)
        if not user:
            raise UserNotFound()

        note = Note(name=name, text=text, priority=priority, parents_id=telegram_id)
        try:
            self.session.add(note)
        except Exception as error:
            raise error
        await self.session.commit()
        return note


    async def delete_note(self, id: int):
        key = await self.session.scalar(select(Note).where(Note.id == id))
        try:
            await self.session.delete(key)
        except Exception as error:
            raise error
        
        await self.session.commit()


    async def get_notes_sorted_priority(self, telegram_id: int, page: int = 1) -> list[Note]:
        # Тут переменные лимитов для количества заметок на странице TODO: добавить в env
        limit = 7
        offset = (page - 1) * limit


        user = await self.get_by_id(telegram_id=telegram_id)
        if not user:
            raise UserNotFound()
        notes = await self.session.scalars(select(Note).where(Note.users == user).order_by(case(
            (Note.priority == Priority.high, 1),
            (Note.priority == Priority.medium, 2),
            (Note.priority == Priority.low, 3),
        )).limit(limit).offset(offset))

        return list(notes)


    async def get_note(self, id: int) -> Note | None:
        note = await self.session.scalar(select(Note).where(Note.id == id))
        if not note:
            return None
        return note
