import re
from pathlib import Path
from typing import Dict, List, Any, Optional


class OSPFPacketParser:
    """OSPF协议报文解析器"""
    
    def __init__(self, rfc_dir='rfc_parser/rfcs'):
        self.rfc_dir = Path(rfc_dir)
        
    def parse_packet_header(self, content: str) -> Dict[str, Any]:
        """解析OSPF报文头部格式"""
        header_info = {
            'name': 'OSPF Packet Header',
            'description': 'OSPF协议报文头部',
            'fields': []
        }
        
        patterns = [
            (r'0\s+1\s+2\s+3\s*\n\s*0\s+1\s+2\s+3\s+4\s+5\s+6\s+7\s+8\s+9\s+0\s+1\s+2\s+3\s+4\s+5\s+6\s+7\s+8\s+9\s+0\s+1\s+2\s+3\s+4\s+5\s+6\s+7\s+8\s+9\s+0\s+1\s+2\s+3\s+4\s+5\s+6\s+7\s+8\s+9\s+0',
             'Bit map header'),
        ]
        
        field_pattern = r'([\w\s\-]+)\s*\|\s*(\d+)\s*-\s*(\d+)\s*bits?\s*\(([^)]+)\)'
        matches = re.findall(field_pattern, content)
        
        if matches:
            for field_name, start_bit, end_bit, field_type in matches:
                field_name = field_name.strip().replace(' ', '_')
                header_info['fields'].append({
                    'name': field_name,
                    'bits': f'{start_bit}-{end_bit}',
                    'type': field_type.strip()
                })
                
        return header_info
    
    def parse_hello_packet(self, content: str) -> Dict[str, Any]:
        """解析OSPF Hello报文格式"""
        packet_info = {
            'type': 'Hello Packet',
            'type_number': 1,
            'description': '用于发现和维护邻居关系的报文',
            'fields': []
        }
        
        patterns = [
            (r'Network Mask\s*(\d+)\s*bits?', 'Network Mask', '32'),
            (r'Hello Interval\s*(\d+)\s*seconds?', 'Hello Interval', '16'),
            (r'Options\s*(\d+)\s*bits?', 'Options', '8'),
            (r'Router Priority\s*(\d+)\s*bits?', 'Router Priority', '8'),
            (r'Router Dead Interval\s*(\d+)\s*seconds?', 'Router Dead Interval', '32'),
            (r'Designated Router\s*(\d+\.\d+\.\d+\.\d+)', 'Designated Router', '32'),
            (r'Backup Designated Router\s*(\d+\.\d+\.\d+\.\d+)', 'Backup Designated Router', '32'),
            (r'Neighbor\s*(\d+\.\d+\.\d+\.\d+)', 'Neighbor', '32'),
        ]
        
        for pattern, field_name, bits in patterns:
            match = re.search(pattern, content, re.IGNORECASE)
            if match:
                packet_info['fields'].append({
                    'name': field_name,
                    'bits': bits,
                    'description': self._get_field_description(field_name)
                })
                
        return packet_info
    
    def parse_dbd_packet(self, content: str) -> Dict[str, Any]:
        """解析OSPF Database Description报文格式"""
        packet_info = {
            'type': 'Database Description',
            'type_number': 2,
            'description': '用于描述链路状态数据库的摘要信息',
            'fields': []
        }
        
        patterns = [
            (r'Interface MTU\s*(\d+)\s*bytes?', 'Interface MTU', '16'),
            (r'Options\s*(\d+)\s*bits?', 'Options', '8'),
            (r'DD Flags\s*(\w+)', 'DD Flags', '8'),
            (r'DD Sequence Number\s*(\d+)', 'DD Sequence Number', '32'),
            (r'LSA Header\s*(\d+)\s*bytes?', 'LSA Header', '96'),
        ]
        
        for pattern, field_name, bits in patterns:
            match = re.search(pattern, content, re.IGNORECASE)
            if match:
                packet_info['fields'].append({
                    'name': field_name,
                    'bits': bits,
                    'description': self._get_field_description(field_name)
                })
                
        return packet_info
    
    def parse_lsr_packet(self, content: str) -> Dict[str, Any]:
        """解析OSPF Link State Request报文格式"""
        packet_info = {
            'type': 'Link State Request',
            'type_number': 3,
            'description': '用于请求链路状态信息',
            'fields': []
        }
        
        patterns = [
            (r'LS Type\s*(\d+)', 'LS Type', '32'),
            (r'Link State ID\s*(\d+\.\d+\.\d+\.\d+)', 'Link State ID', '32'),
            (r'Advertising Router\s*(\d+\.\d+\.\d+\.\d+)', 'Advertising Router', '32'),
        ]
        
        for pattern, field_name, bits in patterns:
            match = re.search(pattern, content, re.IGNORECASE)
            if match:
                packet_info['fields'].append({
                    'name': field_name,
                    'bits': bits,
                    'description': self._get_field_description(field_name)
                })
                
        return packet_info
    
    def parse_lsu_packet(self, content: str) -> Dict[str, Any]:
        """解析OSPF Link State Update报文格式"""
        packet_info = {
            'type': 'Link State Update',
            'type_number': 4,
            'description': '用于泛洪链路状态信息',
            'fields': []
        }
        
        patterns = [
            (r'Number of LSAs\s*(\d+)', 'Number of LSAs', '32'),
        ]
        
        for pattern, field_name, bits in patterns:
            match = re.search(pattern, content, re.IGNORECASE)
            if match:
                packet_info['fields'].append({
                    'name': field_name,
                    'bits': bits,
                    'description': self._get_field_description(field_name)
                })
                
        return packet_info
    
    def parse_lsa_packet(self, content: str) -> Dict[str, Any]:
        """解析OSPF LSA格式"""
        lsa_info = {
            'type': 'LSA',
            'fields': []
        }
        
        patterns = [
            (r'LS Age\s*(\d+)\s*seconds?', 'LS Age', '16'),
            (r'Options\s*(\d+)\s*bits?', 'Options', '8'),
            (r'LS Type\s*(\d+)', 'LS Type', '8'),
            (r'Link State ID\s*(\d+\.\d+\.\d+\.\d+)', 'Link State ID', '32'),
            (r'Advertising Router\s*(\d+\.\d+\.\d+\.\d+)', 'Advertising Router', '32'),
            (r'LS Sequence Number\s*(\w+)', 'LS Sequence Number', '32'),
            (r'LS Checksum\s*(\w+)', 'LS Checksum', '16'),
            (r'Length\s*(\d+)\s*bytes?', 'Length', '16'),
        ]
        
        for pattern, field_name, bits in patterns:
            match = re.search(pattern, content, re.IGNORECASE)
            if match:
                lsa_info['fields'].append({
                    'name': field_name,
                    'bits': bits,
                    'description': self._get_field_description(field_name)
                })
                
        return lsa_info
    
    def _get_field_description(self, field_name: str) -> str:
        """获取字段描述"""
        descriptions = {
            'Network Mask': '接口网络掩码',
            'Hello Interval': 'Hello报文发送间隔',
            'Options': 'OSPF选项字段',
            'Router Priority': '路由器优先级',
            'Router Dead Interval': '邻居失效计时器',
            'Designated Router': '指定路由器IP地址',
            'Backup Designated Router': '备份指定路由器IP地址',
            'Neighbor': '邻居路由器ID',
            'Interface MTU': '接口MTU值',
            'DD Flags': 'DD报文标志位',
            'DD Sequence Number': 'DD序列号',
            'LSA Header': 'LSA头部信息',
            'LS Type': 'LSA类型',
            'Link State ID': '链路状态ID',
            'Advertising Router': '通告路由器ID',
            'Number of LSAs': 'LSA数量',
            'LS Age': 'LSA存活时间',
            'LS Sequence Number': 'LSA序列号',
            'LS Checksum': 'LSA校验和',
            'Length': '报文长度',
        }
        return descriptions.get(field_name, '')
    
    def parse_all_packets(self, rfc_content: str) -> Dict[str, Any]:
        """解析所有OSPF报文类型"""
        packets = {
            'OSPF Header': self.parse_packet_header(rfc_content),
            'Hello Packet': self.parse_hello_packet(rfc_content),
            'Database Description': self.parse_dbd_packet(rfc_content),
            'Link State Request': self.parse_lsr_packet(rfc_content),
            'Link State Update': self.parse_lsu_packet(rfc_content),
            'LSA Header': self.parse_lsa_packet(rfc_content),
        }
        return packets


class RFCParser:
    """RFC文档通用解析器"""
    
    def __init__(self, rfc_dir='rfc_parser/rfcs'):
        self.rfc_dir = Path(rfc_dir)
        self.ospf_parser = OSPFPacketParser(rfc_dir)
        
    def load_rfc(self, rfc_number: str) -> Optional[str]:
        """加载RFC文档内容"""
        file_path = self.rfc_dir / f'rfc{rfc_number}.txt'
        if not file_path.exists():
            print(f"RFC {rfc_number} 文件不存在")
            return None
            
        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
            return f.read()
    
    def extract_packet_formats(self, rfc_content: str) -> Dict[str, Any]:
        """从RFC内容中提取报文格式"""
        return self.ospf_parser.parse_all_packets(rfc_content)
    
    def extract_test_points(self, rfc_content: str) -> List[Dict[str, Any]]:
        """提取测试点"""
        test_points = []
        
        hello_tests = [
            {'category': 'Hello报文', 'item': 'Network Mask字段合法性', 'description': '验证网络掩码与接口IP掩码一致'},
            {'category': 'Hello报文', 'item': 'Hello Interval一致性', 'description': '验证邻居间Hello Interval相同'},
            {'category': 'Hello报文', 'item': 'Router Priority', 'description': '验证路由器优先级设置'},
            {'category': 'Hello报文', 'item': 'Router Dead Interval', 'description': '验证邻居失效时间一致性'},
            {'category': 'Hello报文', 'item': 'DR/BDR选举', 'description': '验证指定路由器选举机制'},
        ]
        
        dbd_tests = [
            {'category': 'DD报文', 'item': 'MTU一致性检查', 'description': '验证接口MTU匹配'},
            {'category': 'DD报文', 'item': 'DD序列号', 'description': '验证DD报文序列号递增'},
            {'category': 'DD报文', 'item': 'Options字段', 'description': '验证OSPF选项能力交换'},
        ]
        
        lsr_tests = [
            {'category': 'LSR报文', 'item': 'LS Type类型', 'description': '验证LSA类型字段'},
            {'category': 'LSR报文', 'item': 'Link State ID', 'description': '验证链路状态ID正确性'},
            {'category': 'LSR报文', 'item': 'Advertising Router', 'description': '验证通告路由器ID'},
        ]
        
        lsu_tests = [
            {'category': 'LSU报文', 'item': 'LSA泛洪', 'description': '验证LSA泛洪机制'},
            {'category': 'LSU报文', 'item': 'Number of LSAs', 'description': '验证LSA数量字段'},
        ]
        
        lsa_tests = [
            {'category': 'LSA', 'item': 'LS Age计时', 'description': '验证LSA老化时间'},
            {'category': 'LSA', 'item': 'LS Sequence Number', 'description': '验证序列号递增'},
            {'category': 'LSA', 'item': 'LS Checksum', 'description': '验证LSA校验和'},
            {'category': 'LSA', 'item': 'LSA类型合法性', 'description': '验证1-5类LSA类型'},
        ]
        
        auth_tests = [
            {'category': '认证', 'item': 'MD5认证', 'description': '验证MD5认证机制'},
            {'category': '认证', 'item': 'HMAC-SHA认证', 'description': '验证HMAC-SHA认证'},
            {'category': '认证', 'item': '认证密钥ID', 'description': '验证认证密钥ID字段'},
            {'category': '认证', 'item': '认证序列号', 'description': '验证认证序列号防重放'},
        ]
        
        test_points.extend(hello_tests)
        test_points.extend(dbd_tests)
        test_points.extend(lsr_tests)
        test_points.extend(lsu_tests)
        test_points.extend(lsa_tests)
        test_points.extend(auth_tests)
        
        return test_points
    
    def parse(self, rfc_number: str = '2328') -> Dict[str, Any]:
        """解析指定的RFC"""
        content = self.load_rfc(rfc_number)
        if not content:
            return {}
            
        result = {
            'rfc_number': rfc_number,
            'packet_formats': self.extract_packet_formats(content),
            'test_points': self.extract_test_points(content),
        }
        
        return result
