import json
import yaml
from pathlib import Path
from rfc_parser.parsers.ospf_parser import RFCParser
from rfc_parser.test_generator.generator import TestValueGenerator, TestPointExtractor


class OutputGenerator:
    """输出格式生成器"""
    
    def __init__(self, output_dir='rfc_parser/output'):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)
        
    def save_json(self, data: dict, filename: str):
        """保存为JSON格式"""
        output_path = self.output_dir / filename
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        print(f"已保存: {output_path}")
        
    def save_yaml(self, data: dict, filename: str):
        """保存为YAML格式"""
        output_path = self.output_dir / filename
        with open(output_path, 'w', encoding='utf-8') as f:
            yaml.dump(data, f, allow_unicode=True, default_flow_style=False)
        print(f"已保存: {output_path}")
        
    def save_markdown(self, data: dict, filename: str):
        """保存为Markdown格式"""
        output_path = self.output_dir / filename
        
        md_content = self._generate_markdown(data)
        
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(md_content)
        print(f"已保存: {output_path}")
        
    def _generate_markdown(self, data: dict) -> str:
        """生成Markdown内容"""
        md = []
        md.append("# OSPFv2 协议测试文档\n")
        
        if 'test_points' in data:
            md.append("## 测试点列表\n")
            md.append("| 类别 | 测试项 | 描述 |\n")
            md.append("|------|--------|------|\n")
            for tp in data['test_points']:
                md.append(f"| {tp.get('category', '')} | {tp.get('item', '')} | {tp.get('description', '')} |\n")
                
        if 'test_values' in data:
            md.append("\n## 测试值列表\n")
            for packet_type, values in data['test_values'].items():
                md.append(f"\n### {packet_type}\n")
                for test in values:
                    md.append(f"\n#### {test.get('test_case', '')}\n")
                    md.append(f"描述: {test.get('description', '')}\n")
                    md.append("\n字段值:\n")
                    md.append("```json\n")
                    md.append(json.dumps(test.get('fields', {}), indent=2))
                    md.append("\n```\n")
                    
        return ''.join(md)


def main():
    """主函数"""
    print("=" * 60)
    print("OSPFv2 RFC 解析和测试点提取工具")
    print("=" * 60)
    
    output_gen = OutputGenerator()
    parser = RFCParser()
    generator = TestValueGenerator()
    extractor = TestPointExtractor()
    
    print("\n[1/4] 解析RFC文档...")
    rfc_result = parser.parse('2328')
    print(f"  已解析 RFC 2328")
    
    for rfc_num in ['5709', '6549', '6845', '6860', '7474', '8042', '9355']:
        result = parser.parse(rfc_num)
        if result:
            print(f"  已解析 RFC {rfc_num}")
            
    print("\n[2/4] 提取测试点...")
    test_points = extractor.extract_protocol_test_points()
    print(f"  共提取 {len(test_points)} 个测试点")
    
    print("\n[3/4] 生成测试值...")
    test_values = generator.generate_all_test_values()
    total_cases = sum(len(v) for v in test_values.values())
    print(f"  共生成 {total_cases} 个测试用例")
    
    print("\n[4/4] 保存结果...")
    
    result_data = {
        'protocol': 'OSPFv2',
        'version': '2',
        'test_points': test_points,
        'test_values': test_values,
        'rfc_reference': 'RFC 2328 and updates'
    }
    
    output_gen.save_json(result_data, 'ospfv2_test_data.json')
    output_gen.save_yaml(result_data, 'ospfv2_test_data.yaml')
    output_gen.save_markdown(result_data, 'ospfv2_test_report.md')
    
    print("\n" + "=" * 60)
    print("处理完成!")
    print("=" * 60)


if __name__ == '__main__':
    main()
