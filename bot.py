import asyncio
import random
from aiogram import Bot, Dispatcher, types, F
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.filters import CommandStart

# ==== 🔧 НАСТРОЙКИ ====
TOKEN = "8318830487:AAFm2TmbnTz3m9ckSLIbb-_WqugFdmCDlXg"
CHANNEL_USERNAME = "@MYTAROLOGY"

# ==== 🎴 КАРТЫ ТАРО ====
cards = [
    {
        "img": "https://i.postimg.cc/brcTv7v3/1.jpg",
        "desc": "Начало пути, спонтанность, вера в лучшее и открытие новых возможностей."
    },
    {
        "img": "https://i.postimg.cc/XYJDt0BZ/2.jpg",
        "desc": "Эта карта символизирует вдохновение, творчество и внутреннюю силу."
    },
    {
        "img": "https://i.postimg.cc/VL7KqHZc/3.jpg",
        "desc": "Период размышлений, поиска себя и верного пути."
    },
    {
        "img": "https://i.postimg.cc/hPrtpVVK/4.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
    {
        "img": "https://i.postimg.cc/hGJ4Dw6m/5.jpg",
        "desc": "Испытание, требующее смелости и веры в себя."
    },
 {
        "img": "https://i.postimg.cc/x86Bbjbc/6.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
 {
        "img": "https://i.postimg.cc/nhjNCJVc/7.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
 {
        "img": "https://i.postimg.cc/7LrthJQ2/8.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
 {
        "img": "https://i.postimg.cc/zGKpsXXL/9.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
 {
        "img": "https://i.postimg.cc/MpVtCKKR/10.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
 {
        "img": "https://i.postimg.cc/y8cnMYYR/11.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
 {
        "img": "https://i.postimg.cc/3xm9sJJm/12.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
 {
        "img": "https://i.postimg.cc/DwL59yy1/13.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
 {
        "img": "https://i.postimg.cc/N0tbBq5K/14.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
 {
        "img": "https://i.postimg.cc/CxkJ3LLH/15.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
 {
        "img": "https://i.postimg.cc/CK0JSTzf/16.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
 {
        "img": "https://i.postimg.cc/YSSRhNz7/10777.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
 {
        "img": "https://i.postimg.cc/VNNgd9Wm/11777.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
 {
        "img": "https://i.postimg.cc/g00snyHG/12777.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
 {
        "img": "https://i.postimg.cc/9ffbrPYW/13777.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
 {
        "img": "https://i.postimg.cc/5ttg65S2/14777.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
 {
        "img": "https://i.postimg.cc/R00dN1LV/15777.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
 {
        "img": "https://i.postimg.cc/7LL9f1nL/16777.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
 {
        "img": "https://i.postimg.cc/kXrTfbqh/17.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
 {
        "img": "https://i.postimg.cc/Hkz3YvXg/1777.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
 {
        "img": "https://i.postimg.cc/9F3LJ7Ck/18.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
 {
        "img": "https://i.postimg.cc/255GVd73/18777.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
 {
        "img": "https://i.postimg.cc/wTKw0mgS/19.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
 {
        "img": "https://i.postimg.cc/s22mvP4B/19777.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
 {
        "img": "https://i.postimg.cc/PrGS2wdG/20.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
 {
        "img": "https://i.postimg.cc/MGG5v0mv/20777.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
 {
        "img": "https://i.postimg.cc/dtM54yJP/21.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
 {
        "img": "https://i.postimg.cc/xdd5cG3J/21777.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
 {
        "img": "https://i.postimg.cc/TY8tCDTG/22.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
 {
        "img": "https://i.postimg.cc/KYYfR7D3/22777.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
 {
        "img": "https://i.postimg.cc/RVrgXHv4/23.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
 {
        "img": "https://i.postimg.cc/g00snyH6/23777.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
 {
        "img": "https://i.postimg.cc/pXNsqFPW/24.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
 {
        "img": "https://i.postimg.cc/zff7VwFh/24777.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
 {
        "img": "https://i.postimg.cc/rF6fQrqy/25.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
 {
        "img": "https://i.postimg.cc/7LL9f1n0/25777.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
 {
        "img": "https://i.postimg.cc/bNXm3tqN/26.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
 {
        "img": "https://i.postimg.cc/k55sBNvx/26777.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
 {
        "img": "https://i.postimg.cc/J4bPgzzf/27.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
 {
        "img": "https://i.postimg.cc/NjDbsCmB/2777.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
 {
        "img": "https://i.postimg.cc/wBB275QX/27777.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
 {
        "img": "https://i.postimg.cc/bNQ3MwvX/28.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
 {
        "img": "https://i.postimg.cc/ZqqHCPxc/28777.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
 {
        "img": "https://i.postimg.cc/SNWD5xKF/29.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
 {
        "img": "https://i.postimg.cc/HLLzV09z/29777.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
 {
        "img": "https://i.postimg.cc/tCh2f4gG/30.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
 {
        "img": "https://i.postimg.cc/mr6wMcmH/30777.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
 {
        "img": "https://i.postimg.cc/qM8jYv7d/31.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
 {
        "img": "https://i.postimg.cc/5tk3vHsz/31777.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
 {
        "img": "https://i.postimg.cc/zXn0MGfN/32.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
 {
        "img": "https://i.postimg.cc/zfPjWLxK/32777.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
 {
        "img": "https://i.postimg.cc/02pc3yNx/33.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
 {
        "img": "https://i.postimg.cc/7LQV7CKM/33777.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
 {
        "img": "https://i.postimg.cc/kXxfZg5J/34.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
 {
        "img": "https://i.postimg.cc/XvD8FZsg/34777.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
 {
        "img": "https://i.postimg.cc/Qxp0PdMX/35.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
 {
        "img": "https://i.postimg.cc/R0bRf3gR/35777.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
 {
        "img": "https://i.postimg.cc/hP9pwtGj/36.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
 {
        "img": "https://i.postimg.cc/mr6wMcmV/36777.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
 {
        "img": "https://i.postimg.cc/m2Q8qgrk/37.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
 {
        "img": "https://i.postimg.cc/kgswJYK9/3777.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
 {
        "img": "https://i.postimg.cc/kXxfZg5D/38.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
 {
        "img": "https://i.postimg.cc/CK6NDZcr/38777.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
 {
        "img": "https://i.postimg.cc/xTKt71dX/39.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
 {
        "img": "https://i.postimg.cc/vmSz910S/39777.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
 {
        "img": "https://i.postimg.cc/DyqBDwzW/40.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
 {
        "img": "https://i.postimg.cc/DzYgsWxD/40777.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
 {
        "img": "https://i.postimg.cc/2842JS5b/41.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
 {
        "img": "https://i.postimg.cc/hG3rxJ2k/41777.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
 {
        "img": "https://i.postimg.cc/sDpw8g2Z/42.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
 {
        "img": "https://i.postimg.cc/hG3rxJ2H/42777.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
 {
        "img": "https://i.postimg.cc/3Jgn6xw0/43.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
 {
        "img": "https://i.postimg.cc/8CnHWFyg/43777.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
 {
        "img": "https://i.postimg.cc/gkvN520Z/44.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
 {
        "img": "https://i.postimg.cc/rpYJWdhL/44777.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
 {
        "img": "https://i.postimg.cc/kXxfZg58/45.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
 {
        "img": "https://i.postimg.cc/vBgvvQKS/45777.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
 {
        "img": "https://i.postimg.cc/4NzBMx3V/46.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
 {
        "img": "https://i.postimg.cc/TwLccRs4/46777.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
 {
        "img": "https://i.postimg.cc/kXxfZg5W/47.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
 {
        "img": "https://i.postimg.cc/13BMm7wy/4777.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
 {
        "img": "https://i.postimg.cc/kXxfZg58/45.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
 {
        "img": "https://i.postimg.cc/vBgvvQKS/45777.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
 {
        "img": "https://i.postimg.cc/4NzBMx3V/46.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
 {
        "img": "https://i.postimg.cc/TwLccRs4/46777.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
 {
        "img": "https://i.postimg.cc/kXxfZg5W/47.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
 {
        "img": "https://i.postimg.cc/13BMm7wy/4777.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
 {
        "img": "https://i.postimg.cc/TwLccRss/47777.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
 {
        "img": "https://i.postimg.cc/sDpw8g2Y/48.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
 {
        "img": "https://i.postimg.cc/632hh9Pg/48777.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
 {
        "img": "https://i.postimg.cc/2Sr2fNqV/49.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
 {
        "img": "https://i.postimg.cc/wvykk6rn/49777.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
 {
        "img": "https://i.postimg.cc/8zNtVgFJ/50.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
 {
        "img": "https://i.postimg.cc/0QMCC84T/50777.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
 {
        "img": "https://i.postimg.cc/4xsBTRKh/51.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
 {
        "img": "https://i.postimg.cc/50YmmxGc/51777.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
 {
        "img": "https://i.postimg.cc/3xYnHQy0/52.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
 {
        "img": "https://i.postimg.cc/hjz00SwR/52777.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
 {
        "img": "https://i.postimg.cc/dVw4Kc7d/53.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
 {
        "img": "https://i.postimg.cc/NM9xxgVt/53777.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
 {
        "img": "https://i.postimg.cc/pLRqtM9z/54.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
{
        "img": "https://i.postimg.cc/bJDRRzMv/54777.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
{
        "img": "https://i.postimg.cc/mgB8GWcw/55.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
{
        "img": "https://i.postimg.cc/LXYVVH7H/55777.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
{
        "img": "https://i.postimg.cc/VkmDcPS4/56.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
{
        "img": "https://i.postimg.cc/DZJcc2Dw/56777.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
{
        "img": "https://i.postimg.cc/YCMbwB4d/57.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
{
        "img": "https://i.postimg.cc/6pczWbnW/5777.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
{
        "img": "https://i.postimg.cc/ZRBLLTgC/57777.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
{
        "img": "https://i.postimg.cc/RZ4Xzx3X/58.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
{
        "img": "https://i.postimg.cc/JnDQQ1gy/58777.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
{
        "img": "https://i.postimg.cc/dVw4Kc7H/59.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
{
        "img": "https://i.postimg.cc/fLtvvwFS/59777.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
{
        "img": "https://i.postimg.cc/P5T2knLV/60.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
{
        "img": "https://i.postimg.cc/d1k99qXT/60777.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
{
        "img": "https://i.postimg.cc/2Sr2fNqK/61.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
{
        "img": "https://i.postimg.cc/TwLccRSD/61777.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
{
        "img": "https://i.postimg.cc/K8xJyhKs/62.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
{
        "img": "https://i.postimg.cc/sXk46kdf/62777.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
{
        "img": "https://i.postimg.cc/jStZrYWm/63.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
{
        "img": "https://i.postimg.cc/50hS7hdN/63777.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
{
        "img": "https://i.postimg.cc/6ptYNx7F/64.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
{
        "img": "https://i.postimg.cc/j5p4gp0S/64777.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
{
        "img": "https://i.postimg.cc/GmKzLgYz/65.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
{
        "img": "https://i.postimg.cc/RFkLsk5h/65777.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
{
        "img": "https://i.postimg.cc/y8jn1p9L/66.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
{
        "img": "https://i.postimg.cc/SsBfTBFJ/66777.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
{
        "img": "https://i.postimg.cc/6pczWbRH/67.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
{
        "img": "https://i.postimg.cc/RZdGSpKZ/6777.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
{
        "img": "https://i.postimg.cc/852mK2Qs/67777.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
{
        "img": "https://i.postimg.cc/fRC5zqX2/68.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
{
        "img": "https://i.postimg.cc/63kfjkJ7/68777.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
{
        "img": "https://i.postimg.cc/K8fQGpLs/69.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
{
        "img": "https://i.postimg.cc/26s7csRL/69777.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
{
        "img": "https://i.postimg.cc/4xPwf2tS/70.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
{
        "img": "https://i.postimg.cc/50hS7hd8/70777.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
{
        "img": "https://i.postimg.cc/FHpGrCc8/71.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
{
        "img": "https://i.postimg.cc/G2Wx7Wwk/71777.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
{
        "img": "https://i.postimg.cc/Dw65vpst/72.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
{
        "img": "https://i.postimg.cc/C13sP3TC/72777.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
{
        "img": "https://i.postimg.cc/sgmKjHSb/73.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
{
        "img": "https://i.postimg.cc/MTCmPC27/73777.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
{
        "img": "https://i.postimg.cc/0ynZkXmT/74.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
{
        "img": "https://i.postimg.cc/1tkrCkhc/74777.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
{
        "img": "https://i.postimg.cc/qvwQJDyf/75.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
{
        "img": "https://i.postimg.cc/C13sP3T4/75777.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
{
        "img": "https://i.postimg.cc/8z4wpXMQ/76.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
{
        "img": "https://i.postimg.cc/4dDQLDkw/76777.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
{
        "img": "https://i.postimg.cc/6pczWbnN/77.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
{
        "img": "https://i.postimg.cc/YCR8rDYS/7777.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
{
        "img": "https://i.postimg.cc/NM3kJ3qp/77777.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
{
        "img": "https://i.postimg.cc/9Qb1mgZH/78.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
{
        "img": "https://i.postimg.cc/NM3kJ3qJ/78777.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
{
        "img": "https://i.postimg.cc/bwgLyVkJ/8777.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
{
        "img": "https://i.postimg.cc/wj2Fq4LM/9777.jpg",
        "desc": "Гармония, равновесие и эмоциональное спокойствие."
    },
]

# ==== ⚙️ ОСНОВНОЙ КОД ====
bot = Bot(token=TOKEN)
dp = Dispatcher()

# Проверка подписки
async def check_subscription(user_id):
    try:
        member = await bot.get_chat_member(chat_id=CHANNEL_USERNAME, user_id=user_id)
        return member.status in ["member", "creator", "administrator"]
    except Exception as e:
        print("Ошибка проверки подписки:", e)
        return False

# ===== Клавиатуры =====
def start_menu():
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="✨ Получить карту Таро", callback_data="get_card")],
        ]
    )
    return keyboard

def card_menu():
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="🔁 Ещё карту", callback_data="get_card")],
            [InlineKeyboardButton(text="🏠 Назад в меню", callback_data="back_to_menu")],
        ]
    )
    return keyboard

# ===== Команда /start =====
@dp.message(CommandStart())
async def start(message: types.Message):
    await message.answer(
        "Привет! 🔮 Я бот Таро. Выбери одно из действий:",
        reply_markup=start_menu()
    )

# ===== Обработка нажатий кнопок =====
@dp.callback_query(F.data == "get_card")
async def get_card(callback: types.CallbackQuery):
    await callback.answer()  # чтобы кнопка не "крутилась"
    user_id = callback.from_user.id
    is_subscribed = await check_subscription(user_id)

    if not is_subscribed:
        keyboard = InlineKeyboardMarkup(
            inline_keyboard=[
                [InlineKeyboardButton(text="📢 Подписаться", url=f"https://t.me/{CHANNEL_USERNAME.strip('@')}")],
                [InlineKeyboardButton(text="✅ Проверить подписку", callback_data="get_card")]
            ]
        )
        await callback.message.answer(
            "⚠️ Ты ещё не подписан на канал!\n"
            "Подпишись и нажми «Проверить подписку».",
            reply_markup=keyboard
        )
        return

    # Выбираем случайную карту
    card = random.choice(cards)
    await callback.message.answer_photo(
        photo=card["img"],  # теперь это URL
        caption=f"{card['desc']}",
        parse_mode="Markdown",
        reply_markup=card_menu()
    )

@dp.callback_query(F.data == "back_to_menu")
async def back_to_menu(callback: types.CallbackQuery):
    await callback.answer()
    await callback.message.answer(
        "🏠 Возврат в главное меню. Выбери действие:",
        reply_markup=start_menu()
    )

# ==== 🚀 ЗАПУСК ====
async def main():
    print("✅ Бот запущен и работает!")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
