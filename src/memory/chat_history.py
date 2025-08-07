import json
from typing import List

from sqlalchemy import Column, Integer, Text, DateTime, JSON, create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from sqlalchemy.sql import func
from langchain_core.chat_history import BaseChatMessageHistory
from langchain_core.messages import ChatMessage, BaseMessage, HumanMessage, AIMessage, message_to_dict, messages_from_dict

from src.config import settings

Base = declarative_base()


class ChatMessage(Base):
    __tablename__ = "chat_message"
    id = Column(Integer, primary_key=True, autoincrement=True)
    session_id = Column(Text, nullable=False, index=True)
    message = Column(JSON, nullable=False)
    create_at = Column(DateTime, server_default=func.now())

    def __repr__(self):
        return f"<ChatMessage(id={self.id}, session_id='{self.session_id}')>"


class ChatMessageHistory(BaseChatMessageHistory):
    def __init__(self, session_id: str, connect_string: str = settings.POSTGRES_URL):
        self.session_id = session_id
        self.engine = create_engine(connect_string)
        self.Session = sessionmaker(
            bind=self.engine, autocommit=False, autoflush=False)
        self._ensure_table_exist()

    def _ensure_table_exist(self):
        Base.metadata.create_all(self.engine)

    @property
    def chat_message(self):
        session = self.Session()
        try:
            messages = session.query(ChatMessage).filter_by(
                session_id=self.session_id).order_by(ChatMessage.create_at)

            messages = [messages_from_dict([msg.message])[0]
                        for msg in messages]
            return messages
        finally:
            session.close()

    def add_message(self, message):
        session = self.Session()
        try:
            message = message_to_dict(message)[0]

            chat_message = ChatMessage(
                session_id=self.session_id,
                message=message
            )

            session.add(chat_message)
            session.commit()
        except Exception as e:
            session.rollback()
            print(f"Error adding message with SQLAlchemy: {e}")

        finally:
            session.close()

    def clear(self):
        session = self.Session()
        try:
            session.query(ChatMessage).filter_by(
                session_id=self.session_id).delete()
            session.commit()
        except Exception as e:
            session.rollback()
            print(f"Error clearing messages with SQLAlchemy: {e}")
        finally:
            session.close()

    def add_user_message(self, message: str):
        return self.add_message(HumanMessage(content=message))

    def add_ai_message(self, message: str):
        return self.add_message(AIMessage(content=message))
